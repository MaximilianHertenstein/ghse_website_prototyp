#!/usr/bin/env python3
"""Prüft, ob Inhalte durch Quellen gedeckt oder ausdrücklich freigegeben sind.

Der Guard vergleicht jede Texteinheit aus `content/` mit einem Korpus aus

  * den aktuell veröffentlichten Seiten und Beiträgen von www.ghse.de,
  * den archivierten Originalseiten unter `recherche/` (falls vorhanden).

Ein Satz gilt als gedeckt, wenn er in einer Quelle nahezu wörtlich vorkommt.
Alles andere muss in `qa/text-freigaben.json` stehen. Damit kann kein neuer,
unbemerkt erfundener Text mehr committet werden, ohne dass er vorher bewusst
freigegeben wurde.

Aufruf:
    python3 qa/text_guard.py                 # gegen text-quellen.json prüfen
    python3 qa/text_guard.py --live          # Quellen neu von www.ghse.de laden
    python3 qa/text_guard.py --neu           # Vorschlag für Freigaben schreiben
    python3 qa/text_guard.py --liste         # ungedeckte Stellen ausgeben

Exit 1, sobald eine Texteinheit weder gedeckt noch freigegeben ist.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import lxml.html as LH
import yaml

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "text-guard"
QUELLEN = Path(__file__).with_name("text-quellen.json")
FREIGABEN = Path(__file__).with_name("text-freigaben.json")
DATEI_FREIGABEN = Path(__file__).with_name("text-dateien-freigaben.json")
FAKTEN = Path(__file__).with_name("fakten-freigaben.txt")
VORSCHLAG = Path(__file__).with_name("text-freigaben-vorschlag.json")
BASIS = "https://www.ghse.de"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) GHSE-Textguard"}
MIN_WOERTER = 4
SCHWELLE = 0.86

SKIP_KEYS = {
    "bild", "bild2", "bild3", "bildAlt", "bild2Alt", "bild3Alt",
    "karteBild", "karteBildAlt", "alt", "url", "link", "ziel", "datei",
    "datum", "date", "weight", "farbe", "downloads", "type", "layout",
    "build", "cascade", "sitemap", "outputs", "aliases", "draft", "toc",
    "comments", "lastmod", "publishDate", "expiryDate", "slug", "order",
    "reihenfolge", "karte", "kategorie",
}


# ---------------------------------------------------------------------------
# Normalisierung

def norm_words(text: str) -> list[str]:
    """Wörter für den Vergleich: klein, ohne Satzzeichen, Umlaute gefaltet."""
    text = html.unescape(text or "")
    text = unicodedata.normalize("NFC", text).lower()
    text = (text.replace("ä", "ae").replace("ö", "oe")
                .replace("ü", "ue").replace("ß", "ss"))
    return re.findall(r"[a-z0-9]+", text)


def norm_text(text: str) -> str:
    return " ".join(norm_words(text))


# ---------------------------------------------------------------------------
# HTML lesen

def html_text(fragment: str) -> str:
    """Sichtbaren Text aus einem HTML-Fragment oder einer ganzen Seite lesen."""
    if not fragment:
        return ""
    try:
        if "<html" in fragment[:200].lower():
            root = LH.fromstring(fragment)
        else:
            root = LH.fragment_fromstring(fragment, create_parent="div")
    except Exception:
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment))
    for el in root.xpath(
        ".//script | .//style | .//noscript | .//svg | .//nav | .//header"
        " | .//footer | .//form | .//iframe"
        ' | .//*[contains(@class, "cookie")]'
        ' | .//*[contains(@class, "consent")]'
        ' | .//*[contains(@class, "wpconsent")]'
        ' | .//*[@data-elementor-type="header" or @data-elementor-type="footer"]'
    ):
        if el.getparent() is not None:
            el.drop_tree()
    return re.sub(r"\s+", " ", " ".join(root.itertext())).strip()


# ---------------------------------------------------------------------------
# Quellen

def _lade_url(url: str, timeout: int = 45) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as antwort:
        return antwort.read()


def _wp_seiten(typ: str) -> list[dict]:
    ergebnis = []
    seite = 1
    while True:
        url = (f"{BASIS}/wp-json/wp/v2/{typ}?per_page=100&page={seite}"
               "&_fields=link,title,content")
        try:
            roh = json.loads(_lade_url(url).decode("utf-8"))
        except urllib.error.HTTPError as fehler:
            if fehler.code == 400:
                break
            raise
        ergebnis.extend(roh)
        if len(roh) < 100:
            break
        seite += 1
        time.sleep(0.2)
    return ergebnis


def _sitemap_urls() -> list[str]:
    urls = []
    for xml in ("wp-sitemap-posts-post-1.xml",
                "wp-sitemap-posts-page-1.xml",
                "wp-sitemap-posts-wpdmpro-1.xml",
                "wp-sitemap-posts-presse-1.xml"):
        try:
            text = _lade_url(f"{BASIS}/{xml}").decode("utf-8", "ignore")
        except Exception:
            continue
        urls += re.findall(r"<loc>([^<]+)</loc>", text)
    return list(dict.fromkeys(
        u for u in urls
        if not u.lower().endswith((".jpg", ".jpeg", ".png", ".webp",
                                   ".pdf", ".mp4", ".zip", ".doc", ".docx"))
    ))


def _hole_html(url: str) -> tuple[str, str]:
    try:
        return url, html_text(_lade_url(url).decode("utf-8", "ignore"))
    except Exception:
        return url, ""


def _archiv_quellen() -> list[dict]:
    """Lokale Originalaufzeichnungen, falls vorhanden (nicht eingecheckt)."""
    docs = []
    recherche_dir = ROOT / "recherche"
    if not recherche_dir.is_dir():
        return docs
    for path in sorted(recherche_dir.rglob("*.html")):
        try:
            docs.append({"label": f"ARCHIV: {path.relative_to(ROOT)}",
                         "text": html_text(path.read_text(encoding="utf-8",
                                                          errors="ignore"))})
        except Exception:
            pass
    for path in sorted(recherche_dir.rglob("*.md")):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
            text = re.sub(r"^---\n.*?\n---\n", " ", text, flags=re.S)
            text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
            text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
            text = re.sub(r"<[^>]+>", " ", text)
            docs.append({"label": f"ARCHIV: {path.relative_to(ROOT)}",
                         "text": text})
        except Exception:
            pass
    return docs


def _live_quellen() -> list[dict]:
    docs: list[dict] = []
    fehler = []
    try:
        for typ in ("pages", "posts"):
            for seite in _wp_seiten(typ):
                titel = html_text(seite.get("title", {}).get("rendered", ""))
                inhalt = html_text(seite.get("content", {}).get("rendered", ""))
                docs.append({"label": f"LIVE {typ}: {seite.get('link', '')}",
                             "text": f"{titel} {inhalt}"})
        urls = _sitemap_urls()
        with ThreadPoolExecutor(max_workers=5) as pool:
            for url, text in pool.map(_hole_html, urls):
                if text:
                    docs.append({"label": f"LIVE HTML: {url}", "text": text})
    except Exception as fehler_obj:
        fehler.append(repr(fehler_obj))
    docs.extend(_archiv_quellen())

    gesehen = set()
    sauber = []
    for doc in docs:
        schluessel = norm_text(doc["text"])
        if len(schluessel) < 30 or schluessel in gesehen:
            continue
        gesehen.add(schluessel)
        sauber.append(doc)
    if len(sauber) < 500:
        sys.exit(f"Quellenabruf unvollständig ({len(sauber)} Dokumente); "
                 "qa/text-quellen.json bleibt unverändert.")
    if fehler:
        print("Warnung beim Quellenabruf: " + "; ".join(fehler),
              file=sys.stderr)
    return sauber


def lade_quellen(*, live: bool = False) -> list[dict]:
    """Eingefrorene Quellen laden; mit --live bewusst neu erzeugen."""
    if live:
        docs = _live_quellen()
        QUELLEN.write_text(json.dumps(docs, ensure_ascii=False),
                           encoding="utf-8")
        print(f"Quellen aktualisiert: {len(docs)} Dokumente -> "
              f"{QUELLEN.relative_to(ROOT)}")
        return docs
    if QUELLEN.exists():
        return json.loads(QUELLEN.read_text(encoding="utf-8"))
    CACHE.mkdir(parents=True, exist_ok=True)
    cache_datei = CACHE / "corpus.json"
    if cache_datei.exists():
        print("Hinweis: nutze alten Cache; qa/text-quellen.json fehlt.",
              file=sys.stderr)
        return json.loads(cache_datei.read_text(encoding="utf-8"))
    sys.exit("qa/text-quellen.json fehlt. Einmal mit --live erzeugen.")


def baue_index(docs: list[dict]) -> tuple[dict, dict]:
    """3- und 4-Gramm-Index für die Kandidatensuche."""
    index3, index4 = {}, {}
    for i, doc in enumerate(docs):
        tokens = norm_words(doc["text"])
        doc["tokens"] = tokens
        doc["joined"] = " ".join(tokens)
        for j in range(len(tokens) - 2):
            index3.setdefault(tuple(tokens[j:j + 3]), set()).add(i)
        for j in range(len(tokens) - 3):
            index4.setdefault(tuple(tokens[j:j + 4]), set()).add(i)
    return index3, index4


# ---------------------------------------------------------------------------
# Trefferprüfung

def _fenster_treffer(unit: list[str], doc: list[str]):
    n = len(unit)
    gesehen = set()
    for j in range(max(0, len(unit) - 3)):
        gram = unit[j:j + 4]
        for pos in range(len(doc) - 3):
            if doc[pos:pos + 4] != gram:
                continue
            lo = max(0, pos - j - 3)
            hi = min(len(doc), pos - j + n + 3)
            if (lo, hi) in gesehen:
                continue
            gesehen.add((lo, hi))
            fenster = doc[lo:hi]
            sm = difflib.SequenceMatcher(None, unit, fenster, autojunk=False)
            bloecke = sm.get_matching_blocks()
            gedeckt = sum(b.size for b in bloecke if b.size >= 2)
            laengster = max((b.size for b in bloecke), default=0)
            yield gedeckt / n, laengster, " ".join(fenster)
            if len(gesehen) >= 12:
                return


def bester_treffer(unit: str, docs: list[dict],
                   index3: dict, index4: dict):
    uw = norm_words(unit)
    n = len(uw)
    if n < MIN_WOERTER:
        return 1.0, n, "", ""
    index = index4 if n >= 6 else index3
    gramme = ([tuple(uw[j:j + 4]) for j in range(n - 3)]
              if n >= 6 else [tuple(uw[j:j + 3]) for j in range(n - 2)])
    zaehler = {}
    for gram in gramme:
        for i in index.get(gram, ()):
            zaehler[i] = zaehler.get(i, 0) + 1
    kandidaten = sorted(zaehler, key=zaehler.get, reverse=True)[:40]
    if not kandidaten and n >= 6:
        # Einzelne Wortänderungen können alle 4-Gramme zerstören.
        for gram in (tuple(uw[j:j + 3]) for j in range(n - 2)):
            for i in index3.get(gram, ()):
                zaehler[i] = zaehler.get(i, 0) + 1
        kandidaten = sorted(zaehler, key=zaehler.get, reverse=True)[:40]
    best = (0.0, 0, "", "")
    for i in kandidaten:
        doc = docs[i]
        if " ".join(uw) in doc["joined"]:
            return 1.0, n, doc["label"], "exakt"
        for score, laengster, fenster in _fenster_treffer(uw, doc["tokens"]):
            if (score, laengster) > (best[0], best[1]):
                best = (score, laengster, doc["label"], fenster)
    return best


# ---------------------------------------------------------------------------
# Inhalte

def _yaml_texte(wert, prefix: str, aus: list):
    if isinstance(wert, dict):
        for key, value in wert.items():
            if key in SKIP_KEYS or key.endswith("Alt"):
                continue
            _yaml_texte(value, f"{prefix}.{key}" if prefix else str(key), aus)
    elif isinstance(wert, list):
        for i, value in enumerate(wert):
            _yaml_texte(value, f"{prefix}[{i}]", aus)
    elif isinstance(wert, str):
        text = wert.strip()
        if not text:
            return
        if text.startswith(("/", "http://", "https://", "mailto:")):
            return
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
            return
        aus.append((prefix or "yaml", text))


def _saetze(text: str):
    text = text.replace("\r\n", "\n")
    for zeile in text.split("\n"):
        zeile = zeile.strip()
        if not zeile:
            continue
        zeile = re.sub(r"^#{1,6}\s*", "", zeile)
        zeile = re.sub(r"^[-*+]\s+", "", zeile)
        zeile = re.sub(r"^\d+[.)]\s+", "", zeile)
        zeile = re.sub(r"^>\s*", "", zeile)
        zeile = zeile.replace("|", " ")
        # Bildbeschreibungen sind Bildmetadaten wie `bildAlt` im Front
        # Matter; sie zählen nicht als Fließtext.
        zeile = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", zeile)
        zeile = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", zeile)
        zeile = re.sub(r"\*\*|__|\*|`", "", zeile)
        zeile = re.sub(r"<br\s*/?>", " ", zeile, flags=re.I)
        zeile = re.sub(r"<[^>]+>", " ", zeile)
        zeile = re.sub(r"\s+", " ", zeile).strip()
        for teil in re.split(r"(?<=[.!?])\s+(?=[A-ZÄÖÜ„\"'(])", zeile):
            if teil.strip():
                yield teil.strip()


def inhaltseinheiten(path: Path) -> list[dict]:
    roh = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", roh, flags=re.S)
    fm, body = ("", roh) if not m else (m.group(1), m.group(2))
    daten = {}
    if fm.strip():
        try:
            daten = yaml.safe_load(fm) or {}
        except yaml.YAMLError:
            daten = {}
    einheiten = []
    for key in ("title", "description"):
        if isinstance(daten.get(key), str) and daten[key].strip():
            einheiten.append((key, daten[key].strip()))
    yaml_texte = []
    _yaml_texte(daten, "", yaml_texte)
    for key, text in yaml_texte:
        if text not in [e[1] for e in einheiten]:
            einheiten.append((key, text))
    body = re.sub(r"\{\{<.*?>\}\}", " ", body, flags=re.S)
    body = re.sub(r"\{\{%.*?%\}\}", " ", body, flags=re.S)
    einheiten.extend(("text", s) for s in _saetze(body))

    gesehen = set()
    ergebnis = []
    for key, text in einheiten:
        schluessel = norm_text(text)
        if not schluessel or schluessel in gesehen:
            continue
        gesehen.add(schluessel)
        try:
            datei = str(path.relative_to(ROOT))
        except ValueError:
            datei = str(path)
        ergebnis.append({"datei": datei, "key": key, "text": text,
                         "tokens": norm_words(text)})
    return ergebnis


def kategorie(key: str) -> str:
    if key == "description":
        return "meta"
    if key in ("kurz", "abschluss", "beschreibung", "teaser"):
        return "karte"
    if key.startswith(("abschnitte", "service", "insta", "termine",
                       "berufsinfo", "schulleben")):
        return "ui"
    if key in ("title", "titel", "untertitel", "name", "funktion"):
        return "struktur"
    return "text"


# ---------------------------------------------------------------------------
# Freigaben und Fakten

def lade_freigaben() -> dict[str, str]:
    if not FREIGABEN.exists():
        return {}
    daten = json.loads(FREIGABEN.read_text(encoding="utf-8"))
    freigaben = {}
    for cat, texte in daten.items():
        if cat.startswith("_") or not isinstance(texte, list):
            continue
        for text in texte:
            schluessel = norm_text(text)
            if not schluessel:
                continue
            if schluessel in freigaben:
                print(f"Warnung: doppelte Freigabe in {cat}: {text[:60]}",
                      file=sys.stderr)
            freigaben[schluessel] = cat
    return freigaben


def lade_datei_freigaben() -> dict[str, dict]:
    if not DATEI_FREIGABEN.exists():
        return {}
    daten = json.loads(DATEI_FREIGABEN.read_text(encoding="utf-8"))
    ergebnis = {}
    for key, wert in daten.items():
        if key.startswith("_"):
            continue
        if isinstance(wert, str):
            ergebnis[key] = {"grund": wert}
        elif isinstance(wert, dict):
            ergebnis[key] = wert
    return ergebnis


def datei_freigabe_fehler(freigaben: dict[str, dict]) -> list[str]:
    fehler = []
    for datei, eintrag in freigaben.items():
        if not isinstance(eintrag, dict):
            continue
        hat_bild = "bild" in eintrag or "sha256" in eintrag
        if not hat_bild:
            continue
        bild = eintrag.get("bild")
        soll = eintrag.get("sha256")
        if not bild or not soll:
            fehler.append(f"{datei}: Bildnachweis unvollständig")
            continue
        pfad = ROOT / bild
        if not pfad.is_file():
            fehler.append(f"{datei}: Bild fehlt: {bild}")
            continue
        ist = hashlib.sha256(pfad.read_bytes()).hexdigest()
        if ist != soll:
            fehler.append(f"{datei}: Bild wurde geändert: {bild}")
    return fehler


def lade_fakten() -> set[str]:
    if not FAKTEN.exists():
        return set()
    fakten = set()
    for zeile in FAKTEN.read_text(encoding="utf-8").splitlines():
        zeile = zeile.strip()
        if not zeile or zeile.startswith("#"):
            continue
        fakten.add(zeile.split("\t", 1)[0].strip().lower())
    return fakten


def extrahiere_fakten(text: str) -> set[str]:
    """Zahlen, Kontakte und Adressen, die gegen die Quellen geprüft werden.

    Seitenzahlen in Klammern und Bestandteile einer Telefonnummer sind keine
    eigenen Fakten; sie würden die Prüfung nur mit Rauschen fluten.
    """
    fakten = set()
    belegt = []

    def merke(m, wert=None):
        fakten.add((wert if wert is not None else m.group()).lower())
        belegt.append((m.start(), m.end()))

    for m in re.finditer(r"[\w.+-]+@[\w.-]+\.\w+", text):
        merke(m)
    for m in re.finditer(r"https?://[^\s)\]]+", text):
        merke(m, m.group().rstrip(".,;"))
    for m in re.finditer(r"\b0\d[\d\s/-]{6,}\b", text):
        merke(m, re.sub(r"\s+", " ", m.group()).strip())

    seiten = [(m.start(), m.end())
              for m in re.finditer(r"\(\s*\d+\s*Seiten?\s*\)", text)]
    for m in re.finditer(r"\b\d[\d.,/]*\b", text):
        if any(a <= m.start() < b for a, b in seiten):
            continue
        if any(a <= m.start() < b for a, b in belegt):
            continue
        fakten.add(m.group().lower())
    return fakten


def korpus_fakten(docs: list[dict]) -> set[str]:
    fakten = set()
    for doc in docs:
        fakten |= extrahiere_fakten(doc["text"])
    return fakten


# ---------------------------------------------------------------------------
# Prüfung

def pruefe(docs: list[dict], *, liste: bool = False, neu: bool = False,
           content_dir: Path | None = None,
           freigaben: dict[str, str] | None = None,
           datei_freigaben: dict[str, str] | None = None,
           bekannte_fakten: set[str] | None = None) -> int:
    index3, index4 = baue_index(docs)
    if freigaben is None:
        freigaben = lade_freigaben()
    if datei_freigaben is None:
        datei_freigaben = lade_datei_freigaben()
    datei_fehler = datei_freigabe_fehler(datei_freigaben)
    if bekannte_fakten is None:
        bekannte_fakten = korpus_fakten(docs) | lade_fakten()

    content_dir = Path(content_dir) if content_dir else ROOT / "content"
    dateien = sorted(content_dir.rglob("*.md"))
    einheiten = []
    for path in dateien:
        einheiten.extend(inhaltseinheiten(path))

    content_texte = {norm_text(e["text"]) for e in einheiten}
    ungenutzte_freigaben = sorted(set(freigaben) - content_texte)

    ungedeckt = []
    freigegeben = 0
    gedeckt = 0
    fakten_warnungen = []
    datei_stats: dict[str, dict[str, int]] = {}
    for einheit in einheiten:
        n = len(einheit["tokens"])
        if n < MIN_WOERTER:
            gedeckt += 1
            continue
        stats = datei_stats.setdefault(einheit["datei"],
                                       {"src": 0, "frei": 0, "total": 0})
        stats["total"] += 1
        score, laengster, label, _ = bester_treffer(
            einheit["text"], docs, index3, index4)
        if score >= SCHWELLE and laengster >= min(6, max(2, n - 1)):
            gedeckt += 1
            stats["src"] += 1
            continue
        schluessel = norm_text(einheit["text"])
        if schluessel in freigaben:
            freigegeben += 1
            stats["frei"] += 1
        else:
            ungedeckt.append({**einheit, "score": round(score, 3),
                              "lang": laengster, "quelle": label,
                              "kategorie": kategorie(einheit["key"])})
        # Faktenprüfung auch für gedeckte und freigegebene Texte.
        for fakt in extrahiere_fakten(einheit["text"]):
            if fakt not in bekannte_fakten:
                fakten_warnungen.append((einheit["datei"],
                                         einheit["text"], fakt))

    seiten_ohne_quelle = [
        (datei, stats) for datei, stats in sorted(datei_stats.items())
        if stats["src"] == 0 and stats["total"] >= 6
        and datei not in datei_freigaben
    ]

    print(f"Geprüfte Dateien: {len(dateien)}")
    print(f"Texteinheiten:    {len(einheiten)}")
    print(f"Quellendeckung:   {gedeckt}")
    print(f"Freigegeben:      {freigegeben}")
    print(f"Ungedeckt:        {len(ungedeckt)}")
    if seiten_ohne_quelle:
        print(f"Seiten ohne Quellendeckung: {len(seiten_ohne_quelle)}")
    if datei_fehler:
        print(f"Bildnachweise fehlerhaft: {len(datei_fehler)}")
    if ungenutzte_freigaben:
        print(f"Freigaben ohne Inhalt: {len(ungenutzte_freigaben)}")
    if fakten_warnungen:
        print(f"Fakten ohne Quelle/Freigabe: {len(fakten_warnungen)}")

    if liste or ungedeckt:
        for eintrag in ungedeckt:
            print(f"\n{eintrag['datei']} [{eintrag['key']}] "
                  f"({eintrag['score']:.2f})")
            print("  " + eintrag["text"])
            if eintrag["quelle"]:
                print("  ~ " + eintrag["quelle"])
    for datei, text, fakt in fakten_warnungen:
        print(f"\nFakt ohne Quelle: {fakt}\n  {datei}: {text}")
    for text in ungenutzte_freigaben:
        print(f"\nFreigabe ohne aktuellen Inhalt: {text[:200]}")
    for datei, stats in seiten_ohne_quelle:
        print(f"\nSeite ohne Quellendeckung: {datei} "
              f"({stats['frei']} freigegeben, {stats['total']} Einheiten)")
    for fehler in datei_fehler:
        print(f"\nBildnachweis: {fehler}")

    if neu:
        gruppen = {}
        for eintrag in ungedeckt:
            gruppen.setdefault(eintrag["kategorie"], []).append(eintrag["text"])
        VORSCHLAG.write_text(json.dumps({
            "_hinweis": "Nach Prüfung in text-freigaben.json übernehmen. "
                        "Nur bewusst freigegebene Texte eintragen.",
            **{k: sorted(set(v)) for k, v in sorted(gruppen.items())},
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"\nVorschlag geschrieben: {VORSCHLAG.relative_to(ROOT)}")
        return 0

    return 1 if (ungedeckt or fakten_warnungen or ungenutzte_freigaben
                 or seiten_ohne_quelle or datei_fehler) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true",
                        help="Quellen neu von www.ghse.de laden")
    parser.add_argument("--neu", action="store_true",
                        help="Vorschlag für text-freigaben.json schreiben")
    parser.add_argument("--liste", action="store_true",
                        help="ungedeckte Stellen auch bei Erfolg ausgeben")
    args = parser.parse_args()
    docs = lade_quellen(live=args.live)
    print(f"Quellen:          {len(docs)} Dokumente")
    return pruefe(docs, liste=args.liste, neu=args.neu)


if __name__ == "__main__":
    sys.exit(main())

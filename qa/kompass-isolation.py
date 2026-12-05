#!/usr/bin/env python3
"""Isolationstest für die achte Gestaltungsvariante „Kompass“.

Prüft, dass die neue CSS-Datei die sieben Bestandsdesigns nicht berühren kann:

  - jeder normale Selektor beginnt mit :root[data-design="kompass"]
  - Token-Regeln an :root, :root:not([data-theme="light"]) und
    :root[data-theme="dark"] enthalten ausschließlich Custom Properties
    (und color-scheme); sie setzen keine sichtbaren Eigenschaften
  - @media/@supports/@print dürfen nur scoped Regeln enthalten
  - @keyframes heißen kp-… (falls vorhanden)
  - keine @import-, http(s)- oder url()-Fremdreferenzen
  - die vier GHSE-Originalfarben stehen unverändert in der Datei
  - Schrift-Partial und Konfiguration verweisen auf die neuen Dateien
  - die bestehenden Schriftfamilien werden nicht überschrieben

Aufruf:  python3 qa/kompass-isolation.py
Exit 1 bei jedem Befund.
"""
import re
import sys
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
CSS = BASIS / "assets/css/kompass.css"
SCHRIFT = BASIS / "layouts/_partials/schriften-kompass.html"
HUGO = BASIS / "hugo.toml"
PARAMS = BASIS / "config/_default/params.toml"
FONTEN = BASIS / "assets/fonts/kompass"
PRAEFIX = ':root[data-design="kompass"]'
TOKEN_SELEKTOREN = {
    ":root",
    ':root:not([data-theme="light"])',
    ':root[data-theme="dark"]',
    PRAEFIX,
    ':root[data-design="kompass"]:not([data-theme="light"])',
    ':root[data-design="kompass"][data-theme="dark"]',
}
ERLAUBTE_AT = {"@media", "@supports", "@print", "@page"}
ORIGINALFARBEN = {"#222d71", "#006ab4", "#ee7330", "#f6dc56"}
BESTANDS_SCHRIFTEN = (
    "Inter", "Hanken Grotesk", "Roboto", "Poppins", "Familjen Grotesk",
    "Piazzolla", "Public Sans", "Archivo",
)


def ohne_kommentare(text):
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def regeln(text):
    """Liefert (prelude, body) für jede geschweifte Regel, auch in @media."""
    text = ohne_kommentare(text)
    ergebnis = []
    stapel = []
    puffer = []
    for zeichen in text:
        if zeichen == "{":
            stapel.append("".join(puffer).strip())
            puffer = []
        elif zeichen == "}":
            if stapel:
                prelude = stapel.pop()
                body = "".join(puffer)
                ergebnis.append((prelude, body))
                puffer = []
        else:
            puffer.append(zeichen)
    return ergebnis


def pruefe_selektoren(text):
    fehler = []
    anzahl = 0
    for prelude, body in regeln(text):
        if not prelude:
            continue
        if prelude.startswith("@"):
            name = prelude.split(None, 1)[0].lower()
            if name not in ERLAUBTE_AT and not name.startswith("@keyframes"):
                fehler.append(f"unerlaubte At-Rule: {prelude[:80]}")
            if name.startswith("@keyframes"):
                kf = prelude.split(None, 1)[1].strip() if " " in prelude else ""
                if not kf.startswith("kp-"):
                    fehler.append(f"Keyframes ohne kp-Präfix: {prelude[:80]}")
            continue
        teile = [t.strip() for t in prelude.split(",")]
        token_regel = all(teil in TOKEN_SELEKTOREN for teil in teile)
        if token_regel:
            for deklaration in body.split(";"):
                if not deklaration.strip():
                    continue
                eigenschaft = deklaration.split(":", 1)[0].strip()
                if not (eigenschaft.startswith("--") or eigenschaft in ("color-scheme", "accent-color")):
                    fehler.append(f"sichtbare Deklaration in Token-Regel: {deklaration.strip()[:80]}")
            continue
        anzahl += 1
        for teil in teile:
            if not (teil.startswith(PRAEFIX)
                    or teil.startswith('html:root[data-design="kompass"]')):
                fehler.append(f"nicht isolierter Selektor: {teil[:120]}")
    return fehler, anzahl


def main():
    fehler = []
    if not CSS.exists():
        print("FEHLT:", CSS)
        return 1
    text = CSS.read_text(encoding="utf-8")

    selektor_fehler, anzahl = pruefe_selektoren(text)
    fehler += selektor_fehler

    for verboten in ("@import", "http://", "https://", "url("):
        if verboten in text:
            fehler.append(f"Fremdreferenz gefunden: {verboten}")

    for farbe in sorted(ORIGINALFARBEN):
        if farbe not in text.lower():
            fehler.append(f"GHSE-Originalfarbe fehlt: {farbe}")

    for familie in BESTANDS_SCHRIFTEN:
        if re.search(rf'font-family\s*:\s*["\']?{re.escape(familie)}', text, re.I):
            fehler.append(f"bestehende Schriftfamilie überschrieben: {familie}")

    if not SCHRIFT.exists():
        fehler.append("Schrift-Partial fehlt")
    else:
        st = SCHRIFT.read_text(encoding="utf-8")
        if 'font-family:"Sora"' not in st:
            fehler.append("Schrift-Partial definiert nicht Sora")
        if 'font-family:"Figtree"' not in st:
            fehler.append("Schrift-Partial definiert nicht Figtree")
        if "sora-var-latin.woff2" not in st:
            fehler.append("Schrift-Partial verweist nicht auf die Sora-Datei")
        if "figtree-var-latin.woff2" not in st:
            fehler.append("Schrift-Partial verweist nicht auf die Figtree-Datei")
        if "http://" in st or "https://" in st:
            fehler.append("Schrift-Partial lädt fremd")

    for datei in ("sora-var-latin.woff2", "figtree-var-latin.woff2"):
        pfad = FONTEN / datei
        if not pfad.exists():
            fehler.append(f"Schriftdatei fehlt: {datei}")
        elif pfad.read_bytes()[:4] != b"wOF2":
            fehler.append(f"keine WOFF2-Datei: {datei}")
    if not (FONTEN / "LIZENZ.txt").exists():
        fehler.append("LIZENZ.txt fehlt")

    if not HUGO.exists() or not PARAMS.exists():
        fehler.append("Konfiguration (hugo.toml/params.toml) fehlt")
    else:
        ht = HUGO.read_text(encoding="utf-8") + PARAMS.read_text(encoding="utf-8")
        if 'id = "kompass"' not in ht:
            fehler.append("Konfiguration registriert kompass nicht")
        if 'css = "css/kompass.css"' not in ht:
            fehler.append("Konfiguration verweist nicht auf kompass.css")
        if 'fonts = "schriften-kompass.html"' not in ht:
            fehler.append("Konfiguration verweist nicht auf das Schrift-Partial")

    print(f"Kompass-Isolation: {anzahl} gestaltende Regeln und {len(TOKEN_SELEKTOREN)} Token-Selektoren geprüft")
    if fehler:
        print(f"Befunde: {len(fehler)}")
        for eintrag in fehler:
            print("  " + eintrag)
        return 1
    print('Alle Regeln sind auf :root[data-design="kompass"] begrenzt; '
          "keine Fremdreferenzen, keine Kollision mit Bestandsschriften.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Bestandsschutz der fünf vorhandenen Gestaltungsvarianten vor Design 6.

Der Schutzstand wurde nach den vom Auftraggeber freigegebenen
Bestands-Fixes (deutscher 404-Titel, echter Zielpfad der Menügruppe
„Schüler“) und der Lesebuch-Kopfleiste aus dem Arbeitsbaum erzeugt
(`--neu`) und wird danach nur noch geprüft. Er umfasst jede Datei unter
`assets/`, `layouts/`, `content/` und `static/`. Später freigegebene
Änderungen sind als feste Ausnahmen eingetragen.

`hugo.toml` und `config/_default/params.toml` sind nicht byte-gleich
geschützt: Die Theme-Registrierung liegt inzwischen in der params-Datei.
Geprüft wird deshalb semantisch – alle Einträge außer `params.designs`
müssen gleich bleiben, die bestehenden Designs müssen unverändert und in
derselben Reihenfolge stehen, und danach dürfen `neo-ruhig` und `kompass`
folgen. Die Redaktion pflegt die Menüs in `config/_default/menus.yaml`.

Aufruf:
    python3 qa/design6-guard.py            # prüfen
    python3 qa/design6-guard.py --neu      # Schutzstand schreiben (nur vor Design 6)
"""
import hashlib
import json
import subprocess
import sys
import tomllib
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
BASELINE = Path(__file__).resolve().parent / "design6-baseline.json"
ORDNER = ("assets", "layouts", "content", "static")
THEME_ID = "design-06"
ZUSATZ_NACH_DESIGN6 = "neo-ruhig"
BLAU = "neo-ruhig-blau"
KOMPASS = "kompass"
ERWARTETE_DESIGNS = ["neobrutalismus", "klar", "funktional", "modern", "lesebuch"]

# Freigegeben: Lesebuch mit Public Sans, Instagram-Feed und die redaktionelle
# Kopfnavigation mit Hinweisleiste.
# Nur diese Hashes weichen vom ursprünglichen Schutzstand ab.
AUSNAHMEN = {
    "assets/css/lesebuch.css": "a7a8cf01ed5e2d478eee31a8b47d1dddd3ad1e721f51d7cfd6e322fdb3aa2109",
    "layouts/_partials/schriften-lesebuch.html": "cc36d16502822e45ab6e1469a080022d72350c257ea25dfb05a0b8eecd440958",
    "static/bilder/themes/lesebuch.webp": "a6fb5c6aabba59c9152466bf67d4d51354b9db28c420b06cf485c3942db5efbb",
    "assets/css/main.css": "7303e23dfa9d6fa95cc4c2789509f685173566e61f3f4aca82c4f932513ce62c",
    "assets/css/funktional.css": "536b4e33a3c8020570ddad6bbd09f048ea36ff2213f6ab504a6fd02fb4c781c1",
    "static/bilder/themes/funktional.webp": "8630ae4c09bc106942225c56906eb30316525f50ff865efc42f56cdcd7a12d57",
    "content/_index.md": "2672babdf0e238b0f8554416be22e19924d3f9dc796e20cc80b83ad774697c20",
    "content/datenschutz.md": "e0bbd2c77d615a7accc785fca9ea15eed17bb20dea563b4003f581b17068923c",
    "layouts/home.html": "181cfbe9a434092a030c3d1f812338ee30b7068795366ddd9a9345a7eb2b8a10",
    "layouts/baseof.html": "fe6c96629daac1313f07088bff1c05875a3fecdd35a69052aa445ced2eec8bf5",
    "layouts/_partials/header.html": "c84ffe1563fe738bb76396dc00cd30e70ffcb1f29f46c545a3cee9ee20a8d753",
    "layouts/_partials/menue.html": "86a6fa73582e04da2e1eb374cc654e58f28a324d5484b73837bab42cb0b87b95",
    # Downloads in den Schularten verweisen jetzt über CMS-Referenzpfade.
    "content/schularten/berufskolleg-informationstechnische-assistenten.md": "0073cd880cb65dafb3f14b5f9c4740b92e8739b2721f4a23915f4b508b5bcb8b",
    "content/schularten/berufsschule.md": "fd727129dbd8de86d269d50506d3901f837d9dfe8aed8429d8cf2a4d630484c2",
    "content/schularten/pflege.md": "1a284309506a230b6a60c589f91f9775aa2b1411b256579eba57af0b4dd3050b",
    "content/schularten/sozialwissenschaftliches-gymnasium/dreijaehriges-sozialwissenschaftliches-gymnasium.md": "9ec79382da70606f4262c953e874cda7fadbaaf5c3b889c0986e1034103861b3",
    "content/schularten/technisches-gymnasium.md": "0262a58eb3623f47855994735751dfc0b2e34fbad47a3e6b171b67252ba55695",
    "content/schularten/zweijahrige-berufsfachschulen.md": "86ecb6c63851891dc21aa0319f4b383c4fe495feb981e4d944d2ee068fc43aa9",
    "layouts/schularten/page.html": "bd1d9440747b1e764db64efb7c53994501b3f0bb44b090338a5c228dc1702259",
}

# Beim Umzug entfernt: vier versehentlich eingecheckte Hugo-Ausgaben unter
# content/public/ (localhost-Sitemap/RSS, keine Inhalte).
GELOESCHT = {
    "content/public/categories/index.xml",
    "content/public/index.xml",
    "content/public/sitemap.xml",
    "content/public/tags/index.xml",
}


def git(*args):
    return subprocess.run(["git", *args], cwd=BASIS, check=True,
                          capture_output=True, text=True).stdout


def dateien():
    liste = []
    for ordner in ORDNER:
        basis = BASIS / ordner
        if not basis.is_dir():
            continue
        for pfad in sorted(basis.rglob("*")):
            if pfad.is_file() and ".git" not in pfad.parts:
                liste.append(str(pfad.relative_to(BASIS)))
    return liste


def sha(pfad):
    return hashlib.sha256((BASIS / pfad).read_bytes()).hexdigest()


def effektive_konfiguration(hugo_text, params_text=""):
    """hugo.toml plus die ausgelagerte params.toml zu einem Stand verbinden."""
    konfiguration = tomllib.loads(hugo_text)
    if params_text.strip():
        konfiguration.setdefault("params", {}).update(tomllib.loads(params_text))
    return konfiguration


def snapshot():
    daten = {
        "base": git("rev-parse", "--short", "HEAD").strip(),
        "hinweis": "Schutzstand nach den freigegebenen Bestands-Fixes; nicht neu erzeugen, nur prüfen.",
        "files": {p: sha(p) for p in dateien()},
        "hugo_toml": (BASIS / "hugo.toml").read_text(encoding="utf-8"),
        "params_toml": (BASIS / "config/_default/params.toml").read_text(encoding="utf-8"),
    }
    BASELINE.write_text(json.dumps(daten, indent=1, sort_keys=True) + "\n",
                        encoding="utf-8")
    print(f"Schutzstand {daten['base']} geschrieben: {len(daten['files'])} Dateien")


def ohne_designs(daten):
    kopie = {k: v for k, v in daten.items() if k != "params"}
    params = dict(daten.get("params", {}))
    params.pop("designs", None)
    kopie["params"] = params
    return kopie


def pruefen():
    daten = json.loads(BASELINE.read_text(encoding="utf-8"))
    fehler = []
    for pfad, soll in daten["files"].items():
        ziel = BASIS / pfad
        if not ziel.exists():
            if pfad not in GELOESCHT:
                fehler.append(f"fehlt: {pfad}")
        elif sha(pfad) != soll and AUSNAHMEN.get(pfad) != sha(pfad):
            fehler.append(f"geändert: {pfad}")

    alt = effektive_konfiguration(daten["hugo_toml"], daten.get("params_toml", ""))
    alt.pop("menus", None)  # Nach config/_default/menus.yaml verschoben.
    neu = effektive_konfiguration(
        (BASIS / "hugo.toml").read_text(encoding="utf-8"),
        (BASIS / "config/_default/params.toml").read_text(encoding="utf-8"),
    )
    alt_designs = alt.get("params", {}).get("designs", [])
    neu_designs = neu.get("params", {}).get("designs", [])
    # Vom Auftraggeber freigegeben: Klar ist jetzt der Einstieg. Nur dieser
    # eine Default-Wechsel wird beim Vergleich neutralisiert.
    alt_vgl = ohne_designs(alt)
    neu_vgl = ohne_designs(neu)
    alt_vgl["params"]["design"] = "klar"
    neu_vgl["params"]["design"] = "klar"
    if neu_vgl != alt_vgl:
        fehler.append("Konfiguration: Änderung außerhalb von params.designs")
    if [d.get("id") for d in alt_designs[:len(ERWARTETE_DESIGNS)]] != ERWARTETE_DESIGNS:
        fehler.append("Schutzstand enthält nicht die fünf erwarteten Designs")
    if neu_designs[:len(alt_designs)] != alt_designs:
        fehler.append("Konfiguration: bestehende Design-Einträge verändert oder umsortiert")
    zusatz = [d.get("id") for d in neu_designs[len(alt_designs):]]
    erlaubt = (
        [],
        [THEME_ID],
        [ZUSATZ_NACH_DESIGN6],
        [THEME_ID, ZUSATZ_NACH_DESIGN6],
        [ZUSATZ_NACH_DESIGN6, KOMPASS],
        [THEME_ID, ZUSATZ_NACH_DESIGN6, KOMPASS],
        [ZUSATZ_NACH_DESIGN6, BLAU, KOMPASS],
    )
    if zusatz not in erlaubt:
        fehler.append("Konfiguration: zusätzliche Designs sind nicht "
                      f'"{THEME_ID}", "{ZUSATZ_NACH_DESIGN6}", '
                      f'"{BLAU}" und "{KOMPASS}"')

    print(f"Schutzstand {daten['base']}: {len(daten['files'])} Dateien geprüft, "
          f"{len(neu_designs)} Designs registriert")
    if fehler:
        print(f"Abweichungen: {len(fehler)}")
        for eintrag in fehler:
            print("  " + eintrag)
        sys.exit(1)
    if zusatz:
        print("Bestehende Varianten unverändert; "
              + ", ".join(f'"{kennung}"' for kennung in zusatz)
              + " additiv ergänzt.")
    elif len(neu_designs) > len(ERWARTETE_DESIGNS):
        print("Vier Bestandsdesigns unverändert; Lesebuch auf Wunsch angepasst; design-06 vorhanden.")
    else:
        print("Fünf bestehende Varianten unverändert; design-06 noch nicht registriert.")


if __name__ == "__main__":
    if "--neu" in sys.argv:
        snapshot()
    else:
        pruefen()

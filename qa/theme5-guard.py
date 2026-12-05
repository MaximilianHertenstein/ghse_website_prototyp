#!/usr/bin/env python3
"""Bestandsschutz der vier vorhandenen Gestaltungsvarianten vor Theme 5.

Der Schutzstand wird beim Start von Theme 5 aus dem damaligen Arbeitsbaum
erzeugt (`--neu`) und danach nur noch geprüft. Er umfasst jede vorhandene
Datei unter `assets/`, `layouts/`, `content/` und `static/` sowie die
Theme-Registrierung in `config/_default/params.toml`.

`hugo.toml` und `config/_default/params.toml` sind nicht byte-gleich
geschützt: Die Theme-Registrierung liegt inzwischen in der params-Datei.
Geprüft wird deshalb semantisch – alle Einträge außer `params.designs`
müssen gleich bleiben, die ersten vier Designs müssen unverändert und in
derselben Reihenfolge stehen, und danach dürfen nur `lesebuch`, `design-06`,
`neo-ruhig` und `kompass` folgen. Die Redaktion pflegt die Menüs inzwischen
in `config/_default/menus.yaml`.

Aufruf:
    python3 qa/theme5-guard.py            # prüfen
    python3 qa/theme5-guard.py --neu      # Schutzstand schreiben (nur vor Theme 5)
"""
import hashlib
import json
import subprocess
import sys
import tomllib
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
BASELINE = Path(__file__).resolve().parent / "theme5-baseline.json"
ORDNER = ("assets", "layouts", "content", "static")
THEME_ID = "lesebuch"
ZUSATZ_NACH_THEME5 = "design-06"
ZUSATZ_NACH_DESIGN6 = "neo-ruhig"
BLAU = "neo-ruhig-blau"
KOMPASS = "kompass"

# Freigegeben: 404-Titel, Instagram-Feed und die redaktionelle Kopfnavigation
# mit Hinweisleiste.
# Nur diese Hashes weichen vom ursprünglichen Schutzstand ab.
AUSNAHMEN = {
    "layouts/baseof.html": "fe6c96629daac1313f07088bff1c05875a3fecdd35a69052aa445ced2eec8bf5",
    "layouts/_partials/header.html": "c84ffe1563fe738bb76396dc00cd30e70ffcb1f29f46c545a3cee9ee20a8d753",
    "layouts/_partials/menue.html": "86a6fa73582e04da2e1eb374cc654e58f28a324d5484b73837bab42cb0b87b95",
    "assets/css/main.css": "7303e23dfa9d6fa95cc4c2789509f685173566e61f3f4aca82c4f932513ce62c",
    "assets/css/funktional.css": "536b4e33a3c8020570ddad6bbd09f048ea36ff2213f6ab504a6fd02fb4c781c1",
    "static/bilder/themes/funktional.webp": "8630ae4c09bc106942225c56906eb30316525f50ff865efc42f56cdcd7a12d57",
    "content/_index.md": "2672babdf0e238b0f8554416be22e19924d3f9dc796e20cc80b83ad774697c20",
    "content/datenschutz.md": "e0bbd2c77d615a7accc785fca9ea15eed17bb20dea563b4003f581b17068923c",
    "layouts/home.html": "181cfbe9a434092a030c3d1f812338ee30b7068795366ddd9a9345a7eb2b8a10",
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
    """Alle vorhandenen Dateien der geschützten Ordner, relativ zum Projekt."""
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
        "hinweis": "Schutzstand vor Theme 5; nur additiv ändern.",
        "files": {p: sha(p) for p in dateien()},
        "hugo_toml": (BASIS / "hugo.toml").read_text(encoding="utf-8"),
        "params_toml": (BASIS / "config/_default/params.toml").read_text(encoding="utf-8"),
    }
    BASELINE.write_text(json.dumps(daten, indent=1, sort_keys=True) + "\n",
                        encoding="utf-8")
    print(f"Schutzstand {daten['base']} geschrieben: {len(daten['files'])} Dateien")


def ohne_freigegebene_aenderungen(daten):
    kopie = ohne_designs(daten)
    # Vom Auftraggeber freigegeben: Klar ist jetzt der Einstieg.
    kopie["params"]["design"] = "klar"
    return kopie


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
    if ohne_freigegebene_aenderungen(neu) != ohne_freigegebene_aenderungen(alt):
        fehler.append("Konfiguration: Änderung außerhalb von params.designs")
    if neu_designs[:len(alt_designs)] != alt_designs:
        fehler.append("Konfiguration: bestehende Design-Einträge verändert oder umsortiert")
    zusatz = [d.get("id") for d in neu_designs[len(alt_designs):]]
    erlaubt = (
        [],
        [THEME_ID],
        [THEME_ID, ZUSATZ_NACH_THEME5],
        [THEME_ID, ZUSATZ_NACH_THEME5, ZUSATZ_NACH_DESIGN6],
        [THEME_ID, ZUSATZ_NACH_THEME5, ZUSATZ_NACH_DESIGN6, KOMPASS],
        [THEME_ID, ZUSATZ_NACH_THEME5, ZUSATZ_NACH_DESIGN6, BLAU, KOMPASS],
    )
    if zusatz not in erlaubt:
        fehler.append("Konfiguration: zusätzliche Designs sind nicht lesebuch, "
                      "design-06, neo-ruhig, neo-ruhig-blau und kompass")

    print(f"Schutzstand {daten['base']}: {len(daten['files'])} Dateien geprüft, "
          f"{len(alt_designs)} bestehende Designs")
    if fehler:
        print(f"Abweichungen: {len(fehler)}")
        for eintrag in fehler:
            print("  " + eintrag)
        sys.exit(1)
    print("Vier bestehende Varianten unverändert; Konfiguration nur additiv erweitert.")


if __name__ == "__main__":
    if "--neu" in sys.argv:
        snapshot()
    else:
        pruefen()

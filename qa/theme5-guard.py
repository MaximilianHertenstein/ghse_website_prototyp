#!/usr/bin/env python3
"""Bestandsschutz der vier vorhandenen Gestaltungsvarianten vor Theme 5.

Der Schutzstand wird beim Start von Theme 5 aus dem damaligen Arbeitsbaum
erzeugt (`--neu`) und danach nur noch geprüft. Er umfasst jede vorhandene
Datei unter `assets/`, `layouts/`, `content/` und `static/` sowie die
Theme-Registrierung in `hugo.toml`.

`hugo.toml` ist nicht byte-gleich geschützt: Theme 5 und die späteren
Varianten brauchen dort je einen zusätzlichen `[[params.designs]]`-Block.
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
KOMPASS = "kompass"

# Freigegeben: 404-Titel, Instagram-Feed und die redaktionelle Kopfnavigation
# mit Hinweisleiste.
# Nur diese Hashes weichen vom ursprünglichen Schutzstand ab.
AUSNAHMEN = {
    "layouts/baseof.html": "a04be92df89e852f200b15a4bcb4f0a317091d170e282c44dd4739b38dbed439",
    "layouts/_partials/header.html": "c84ffe1563fe738bb76396dc00cd30e70ffcb1f29f46c545a3cee9ee20a8d753",
    "layouts/_partials/menue.html": "86a6fa73582e04da2e1eb374cc654e58f28a324d5484b73837bab42cb0b87b95",
    "assets/css/main.css": "7303e23dfa9d6fa95cc4c2789509f685173566e61f3f4aca82c4f932513ce62c",
    "content/_index.md": "83041af2cd03deb692e891631d2630e19648597b17ceb95ccb9666f31e5fa265",
    "content/datenschutz.md": "e0bbd2c77d615a7accc785fca9ea15eed17bb20dea563b4003f581b17068923c",
    "layouts/home.html": "e3279722d56009b828a2e1cf36156643d81be8a3fa3fefc2d9ae46bb50f8ac61",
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


def snapshot():
    daten = {
        "base": git("rev-parse", "--short", "HEAD").strip(),
        "hinweis": "Schutzstand vor Theme 5; nur additiv ändern.",
        "files": {p: sha(p) for p in dateien()},
        "hugo_toml": (BASIS / "hugo.toml").read_text(encoding="utf-8"),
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

    alt = tomllib.loads(daten["hugo_toml"])
    alt.pop("menus", None)  # Nach config/_default/menus.yaml verschoben.
    neu = tomllib.loads((BASIS / "hugo.toml").read_text(encoding="utf-8"))
    alt_designs = alt.get("params", {}).get("designs", [])
    neu_designs = neu.get("params", {}).get("designs", [])
    if ohne_freigegebene_aenderungen(neu) != ohne_freigegebene_aenderungen(alt):
        fehler.append("hugo.toml: Änderung außerhalb von params.designs")
    if neu_designs[:len(alt_designs)] != alt_designs:
        fehler.append("hugo.toml: bestehende Design-Einträge verändert oder umsortiert")
    zusatz = [d.get("id") for d in neu_designs[len(alt_designs):]]
    erlaubt = (
        [],
        [THEME_ID],
        [THEME_ID, ZUSATZ_NACH_THEME5],
        [THEME_ID, ZUSATZ_NACH_THEME5, ZUSATZ_NACH_DESIGN6],
        [THEME_ID, ZUSATZ_NACH_THEME5, ZUSATZ_NACH_DESIGN6, KOMPASS],
    )
    if zusatz not in erlaubt:
        fehler.append("hugo.toml: zusätzliche Designs sind nicht lesebuch, "
                      "design-06, neo-ruhig und kompass")

    print(f"Schutzstand {daten['base']}: {len(daten['files'])} Dateien geprüft, "
          f"{len(alt_designs)} bestehende Designs")
    if fehler:
        print(f"Abweichungen: {len(fehler)}")
        for eintrag in fehler:
            print("  " + eintrag)
        sys.exit(1)
    print("Vier bestehende Varianten unverändert; hugo.toml nur additiv erweitert.")


if __name__ == "__main__":
    if "--neu" in sys.argv:
        snapshot()
    else:
        pruefen()

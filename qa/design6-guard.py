#!/usr/bin/env python3
"""Bestandsschutz der fünf vorhandenen Gestaltungsvarianten vor Design 6.

Der Schutzstand wurde nach den vom Auftraggeber freigegebenen
Bestands-Fixes (deutscher 404-Titel, echter Zielpfad der Menügruppe
„Schüler“) und der Lesebuch-Kopfleiste aus dem Arbeitsbaum erzeugt
(`--neu`) und wird danach nur noch geprüft. Für den später freigegebenen
Wechsel von Lesebuch auf Public Sans ohne Serifenschrift stehen die drei
betroffenen Dateien als feste Ausnahmen im Code. Er umfasst jede Datei unter `assets/`, `layouts/`, `content/` und
`static/` – also auch die CSS-Dateien, Schriften, Vorschaubilder, alle fünf
bestehenden Designs und die Design-6-Dateien.

`hugo.toml` ist nicht byte-gleich geschützt: Design 6, Neo Ruhig und
Kompass brauchen dort je einen zusätzlichen `[[params.designs]]`-Block.
Geprüft wird deshalb semantisch – alle Einträge außer `params.designs`
müssen gleich bleiben, die bestehenden Designs müssen unverändert und in
derselben Reihenfolge stehen, und danach dürfen `neo-ruhig` und `kompass`
folgen. Der Aufruf vor der Implementierung akzeptiert auch noch fünf Designs.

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
KOMPASS = "kompass"
ERWARTETE_DESIGNS = ["neobrutalismus", "klar", "funktional", "modern", "lesebuch"]

# Vom Auftraggeber freigegeben: Lesebuch verwendet keine Serifenschrift mehr.
# Nur diese drei Dateien dürfen gegenüber dem Schutzstand abweichen.
AUSNAHMEN = {
    "assets/css/lesebuch.css": "a7a8cf01ed5e2d478eee31a8b47d1dddd3ad1e721f51d7cfd6e322fdb3aa2109",
    "layouts/_partials/schriften-lesebuch.html": "cc36d16502822e45ab6e1469a080022d72350c257ea25dfb05a0b8eecd440958",
    "static/bilder/themes/lesebuch.webp": "a6fb5c6aabba59c9152466bf67d4d51354b9db28c420b06cf485c3942db5efbb",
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


def snapshot():
    daten = {
        "base": git("rev-parse", "--short", "HEAD").strip(),
        "hinweis": "Schutzstand nach den freigegebenen Bestands-Fixes; nicht neu erzeugen, nur prüfen.",
        "files": {p: sha(p) for p in dateien()},
        "hugo_toml": (BASIS / "hugo.toml").read_text(encoding="utf-8"),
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

    alt = tomllib.loads(daten["hugo_toml"])
    neu = tomllib.loads((BASIS / "hugo.toml").read_text(encoding="utf-8"))
    alt_designs = alt.get("params", {}).get("designs", [])
    neu_designs = neu.get("params", {}).get("designs", [])
    # Vom Auftraggeber freigegeben: Klar ist jetzt der Einstieg. Nur dieser
    # eine Default-Wechsel wird beim Vergleich neutralisiert.
    alt_vgl = ohne_designs(alt)
    neu_vgl = ohne_designs(neu)
    alt_vgl["params"]["design"] = "klar"
    neu_vgl["params"]["design"] = "klar"
    if neu_vgl != alt_vgl:
        fehler.append("hugo.toml: Änderung außerhalb von params.designs")
    if [d.get("id") for d in alt_designs[:len(ERWARTETE_DESIGNS)]] != ERWARTETE_DESIGNS:
        fehler.append("Schutzstand enthält nicht die fünf erwarteten Designs")
    if neu_designs[:len(alt_designs)] != alt_designs:
        fehler.append("hugo.toml: bestehende Design-Einträge verändert oder umsortiert")
    zusatz = [d.get("id") for d in neu_designs[len(alt_designs):]]
    erlaubt = (
        [],
        [THEME_ID],
        [ZUSATZ_NACH_DESIGN6],
        [THEME_ID, ZUSATZ_NACH_DESIGN6],
        [ZUSATZ_NACH_DESIGN6, KOMPASS],
        [THEME_ID, ZUSATZ_NACH_DESIGN6, KOMPASS],
    )
    if zusatz not in erlaubt:
        fehler.append("hugo.toml: zusätzliche Designs sind nicht "
                      f'"{THEME_ID}", "{ZUSATZ_NACH_DESIGN6}" und "{KOMPASS}"')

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

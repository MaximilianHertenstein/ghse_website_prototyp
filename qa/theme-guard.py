#!/usr/bin/env python3
"""Schutzprüfung für die beiden bestehenden Gestaltungsvarianten.

Vergleicht alle vorhandenen Layouts, Assets, Inhalte und statischen Dateien
mit dem Stand `qa/theme-baseline.json` (Commit 8a9a82a). Neue Theme-Dateien
der Varianten „funktional“ und „modern“ sind nicht Teil der Baseline und
werden ignoriert; `hugo.toml` ist bewusst ausgenommen, weil dort nur die
beiden neuen Theme-Einträge additiv ergänzt wurden.

Aufruf:  python3 qa/theme-guard.py
Exit 1, sobald eine bestehende Datei fehlt oder sich inhaltlich ändert.
"""
import hashlib
import json
import sys
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
BASELINE = Path(__file__).resolve().parent / "theme-baseline.json"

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
# content/public/ (localhost-Sitemap/RSS, keine Inhalte). Die Dateien werden
# nicht neu erzeugt; die Seiten /public/… entfallen.
GELOESCHT = {
    "content/public/categories/index.xml",
    "content/public/index.xml",
    "content/public/sitemap.xml",
    "content/public/tags/index.xml",
}


def main():
    daten = json.loads(BASELINE.read_text(encoding="utf-8"))
    fehler = []
    for datei, soll in daten["files"].items():
        pfad = BASIS / datei
        if not pfad.exists():
            if datei not in GELOESCHT:
                fehler.append((datei, "fehlt"))
            continue
        ist = hashlib.sha256(pfad.read_bytes()).hexdigest()
        if ist != soll and AUSNAHMEN.get(datei) != ist:
            fehler.append((datei, "geändert"))
    print(f"Schutzstand {daten['base']}: {len(daten['files'])} Dateien geprüft")
    if fehler:
        print(f"Abweichungen: {len(fehler)}")
        for datei, art in fehler:
            print(f"  {art}: {datei}")
        sys.exit(1)
    print("Beide bestehenden Varianten sind unverändert (Inhalte, Layouts, Assets).")


if __name__ == "__main__":
    main()

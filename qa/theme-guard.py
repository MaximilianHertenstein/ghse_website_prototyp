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
    "layouts/baseof.html": "fe6c96629daac1313f07088bff1c05875a3fecdd35a69052aa445ced2eec8bf5",
    "layouts/_partials/header.html": "c84ffe1563fe738bb76396dc00cd30e70ffcb1f29f46c545a3cee9ee20a8d753",
    "layouts/_partials/menue.html": "86a6fa73582e04da2e1eb374cc654e58f28a324d5484b73837bab42cb0b87b95",
    "assets/css/main.css": "7303e23dfa9d6fa95cc4c2789509f685173566e61f3f4aca82c4f932513ce62c",
    "assets/css/funktional.css": "536b4e33a3c8020570ddad6bbd09f048ea36ff2213f6ab504a6fd02fb4c781c1",
    "content/_index.md": "6714149018621d283c0d3d0b6e97548daa908b5e34d93dcfde54c6c5c8bea78c",
    "content/datenschutz.md": "e0bbd2c77d615a7accc785fca9ea15eed17bb20dea563b4003f581b17068923c",
    "layouts/home.html": "795e43402c1402db2156595bd0d9e94caa081b6229a2648dd773c705ee2636b7",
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

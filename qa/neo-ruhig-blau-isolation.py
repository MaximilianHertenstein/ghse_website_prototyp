#!/usr/bin/env python3
"""Isolationstest für „Neo Ruhig Blau“ (neo-ruhig-blau).

Die Variante erbt Neo Ruhig und ändert nur den Hero:

  - jeder Selektor beginnt mit :root[data-design="neo-ruhig-blau"]
  - keine Drehung, keine Neigung, keine Fremdreferenz
  - der Hero steht auf GHSE-Blau, die Schrift auf Weiß
  - Konfiguration registriert die Variante und ihre CSS-Datei

Aufruf:  python3 qa/neo-ruhig-blau-isolation.py
Exit 1 bei jedem Befund.
"""
import re
import sys
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
CSS = BASIS / "assets/css/neo-ruhig-blau.css"
HUGO = BASIS / "hugo.toml"
PARAMS = BASIS / "config/_default/params.toml"
PRAEFIX = ':root[data-design="neo-ruhig-blau"]'


def ohne_kommentare(text):
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def regeln(text):
    text = ohne_kommentare(text)
    return [(m.group(1).strip(), m.group(2).strip())
            for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", text)]


def main():
    fehler = []
    if not CSS.exists():
        print("FEHLT:", CSS)
        return 1
    text = CSS.read_text(encoding="utf-8")

    for selektor, _ in regeln(text):
        if selektor.startswith("@"):
            fehler.append(f"unerlaubte At-Rule: {selektor[:80]}")
            continue
        for teil in [t.strip() for t in selektor.split(",")]:
            if not teil.startswith(PRAEFIX):
                fehler.append(f"nicht isolierter Selektor: {teil[:120]}")

    for verboten in ("@import", "http://", "https://", "rotate(", "skew("):
        if verboten in text:
            fehler.append(f"Fremdreferenz oder Schräglage gefunden: {verboten}")

    if "background: var(--blau)" not in text:
        fehler.append("Hero-Hintergrund ist nicht als GHSE-Blau gesetzt")
    if "color: var(--weiss)" not in text:
        fehler.append("Hero-Schrift ist nicht als Weiß gesetzt")
    if "transform: none" not in text:
        fehler.append("Begradigung der Neo-Flächen fehlt")

    if not HUGO.exists() or not PARAMS.exists():
        fehler.append("Konfiguration (hugo.toml/params.toml) fehlt")
    else:
        ht = HUGO.read_text(encoding="utf-8") + PARAMS.read_text(encoding="utf-8")
        if 'id = "neo-ruhig-blau"' not in ht:
            fehler.append("Konfiguration registriert neo-ruhig-blau nicht")
        if 'css = "css/neo-ruhig-blau.css"' not in ht:
            fehler.append("Konfiguration verweist nicht auf neo-ruhig-blau.css")

    regeln_anzahl = len(regeln(text))
    print(f"Neo-Ruhig-Blau-Isolation: {regeln_anzahl} Regeln geprüft")
    if fehler:
        print(f"Befunde: {len(fehler)}")
        for eintrag in fehler:
            print("  " + eintrag)
        return 1
    print('Alle Regeln sind auf :root[data-design="neo-ruhig-blau"] begrenzt; '
          "der Hero ist GHSE-blau mit weißer Schrift.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

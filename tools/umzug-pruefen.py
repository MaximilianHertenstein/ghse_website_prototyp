#!/usr/bin/env python3
"""Prüft einen Produktionsbau für den Umzug auf www.ghse.de.

Geprüft wird:
  - Pflichtdateien (Startseite, 404, Sitemap, robots.txt, .htaccess)
  - keine GitHub-Pages-/Localhost-Adressen im Bau
  - Sitemap und robots.txt zeigen auf die Produktionsdomain
  - Canonical-Adressen zeigen auf die Produktionsdomain
  - jede exakte .htaccess-Weiterleitung zeigt auf eine vorhandene Seite
  - Ankerziele der Weiterleitungen existieren in der Zielseite
  - Sicherheits- und 404-Regeln sind vorhanden
  - die nackte Domain ghse.de wird nicht umgeleitet (sie gehört zu IServ)
  - die HTTPS-Regel für www.ghse.de ist vorhanden

Aufruf:
    hugo --baseURL https://www.ghse.de/ --minify --gc
    python3 tools/umzug-htaccess.py --out public/.htaccess
    python3 tools/umzug-pruefen.py public
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

STANDARD_BASIS = "https://www.ghse.de/"


def datei_zu_pfad(basis, pfad):
    """Mögliche Dateien für eine URL im gebauten Verzeichnis."""
    pfad = unquote(pfad.split("#", 1)[0].split("?", 1)[0])
    if pfad.startswith("/"):
        pfad = pfad[1:]
    if pfad == "":
        return [basis / "index.html"]
    if pfad.endswith("/"):
        return [basis / pfad / "index.html"]
    return [basis / pfad, basis / (pfad + ".html"), basis / pfad / "index.html"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("verzeichnis", nargs="?", default="public")
    parser.add_argument("--base", default=STANDARD_BASIS)
    args = parser.parse_args()
    basis = Path(args.verzeichnis).resolve()
    base = args.base.rstrip("/") + "/"
    fehler = []
    hinweise = []

    if not basis.is_dir():
        print(f"FEHLT: {basis}")
        return 1

    pflicht = ["index.html", "404.html", "sitemap.xml", "robots.txt", ".htaccess"]
    for name in pflicht:
        if not (basis / name).is_file():
            fehler.append(f"Pflichtdatei fehlt: {name}")

    # Nur lokale Verweise auf den GitHub-Pages-Unterpfad sind ein Fehler.
    # Die Feed-Adresse auf raw.githubusercontent.com enthält den
    # Repository-Namen als Teil ihres Pfads und ist ausdrücklich erlaubt.
    verboten = [
        "localhost:1313",
        "127.0.0.1",
        "maximilianhertenstein.github.io",
        '="/ghse_website_prototyp/',
        "='/ghse_website_prototyp/",
        "url(/ghse_website_prototyp/",
        "http://www.ghse.de",
        "http://ghse.de",
    ]
    geprueft = 0
    for pfad in basis.rglob("*"):
        if not pfad.is_file() or pfad.suffix.lower() not in (".html", ".xml", ".css", ".js", ".txt"):
            continue
        text = pfad.read_text(encoding="utf-8", errors="replace")
        geprueft += 1
        for wort in verboten:
            if wort in text:
                fehler.append(f"{pfad.relative_to(basis)}: verbotene Adresse {wort}")
                break

    robots = basis / "robots.txt"
    if robots.is_file():
        if f"Sitemap: {base}sitemap.xml" not in robots.read_text(encoding="utf-8"):
            fehler.append("robots.txt verweist nicht auf die Produktions-Sitemap")

    sitemap = basis / "sitemap.xml"
    if sitemap.is_file():
        locs = re.findall(r"<loc>(.*?)</loc>", sitemap.read_text(encoding="utf-8"))
        if not locs:
            fehler.append("sitemap.xml enthält keine Adressen")
        for loc in locs:
            if not loc.startswith(base):
                fehler.append(f"sitemap.xml: Adresse außerhalb der Produktionsdomain: {loc}")
                break

    canonicals = 0
    for pfad in basis.rglob("*.html"):
        text = pfad.read_text(encoding="utf-8", errors="replace")
        for treffer in re.finditer(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', text, re.I):
            canonicals += 1
            if not treffer.group(1).startswith(base):
                fehler.append(f"{pfad.relative_to(basis)}: Canonical außerhalb der Produktionsdomain")
                break
    if canonicals == 0:
        fehler.append("keine Canonical-Adresse gefunden")

    htaccess = basis / ".htaccess"
    if htaccess.is_file():
        text = htaccess.read_text(encoding="utf-8")
        for pflichtzeile in ("RewriteEngine On", "ErrorDocument 404 /404.html",
                             "X-Content-Type-Options", "Referrer-Policy"):
            if pflichtzeile not in text:
                fehler.append(f".htaccess: Pflichtzeile fehlt: {pflichtzeile}")
        if "HTTP_HOST} ^ghse\\.de$" in text:
            fehler.append(".htaccess: ghse.de ohne www wird umgeleitet; der Host gehört zu IServ")
        if "HTTP_HOST} ^www\\.ghse\\.de$" not in text:
            fehler.append(".htaccess: HTTPS-Regel für www.ghse.de fehlt")
        for zeile in text.splitlines():
            m = re.match(r"RedirectMatch\s+(\d{3})\s+(\S+)(?:\s+(\S+))?$", zeile.strip())
            if not m:
                continue
            code, _, ziel = m.groups()
            if code == "410" or not ziel:
                continue
            if ziel.startswith("https://"):
                continue
            if not ziel.startswith("/"):
                fehler.append(f".htaccess: Ziel ist weder intern noch https: {ziel}")
                continue
            kandidaten = datei_zu_pfad(basis, ziel)
            vorhanden = next((k for k in kandidaten if k.is_file()), None)
            if not vorhanden:
                fehler.append(f".htaccess: Weiterleitungsziel fehlt im Bau: {ziel}")
                continue
            if "#" in ziel:
                anker = unquote(ziel.split("#", 1)[1])
                if not re.search(rf'\bid="{re.escape(anker)}"', vorhanden.read_text(encoding="utf-8", errors="replace")):
                    fehler.append(f".htaccess: Anker fehlt in {ziel}")

    print(f"Bau: {basis}")
    print(f"Domain: {base}")
    print(f"Geprüfte Textdateien: {geprueft}; Canonicals: {canonicals}")
    for hinweis in hinweise:
        print(f"  HINWEIS {hinweis}")
    if fehler:
        print(f"Befunde: {len(fehler)}")
        for eintrag in fehler:
            print("  " + eintrag)
        return 1
    print("Produktionsbau ist umzugsfertig: Domain, Sitemap, Canonicals und Weiterleitungen stimmen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

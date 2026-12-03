#!/usr/bin/env python3
"""Erzeugt die Apache-Konfiguration für den Umzug auf www.ghse.de.

Die nackte Domain `ghse.de` gehört zu IServ (IServ-Anmeldung, Mail) und
wird hier bewusst nicht umgeleitet. Umgestellt wird nur `www.ghse.de`.

Quelle der Weiterleitungen ist `umzug/weiterleitungen.csv`. Die erzeugte
Datei wird nur in den FTP-Bau gelegt; sie gehört bewusst nicht nach
`static/`, damit GitHub Pages sie nicht als Datei ausliefert.

Aufruf:
    python3 tools/umzug-htaccess.py --out public/.htaccess
    python3 tools/umzug-htaccess.py --out /tmp/ghse/.htaccess
"""
import argparse
import re
import sys
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
QUELLE = BASIS / "umzug" / "weiterleitungen.csv"


def lies_weiterleitungen():
    zeilen = []
    gesehen = set()
    for nummer, roh in enumerate(QUELLE.read_text(encoding="utf-8").splitlines(), 1):
        zeile = roh.strip()
        if not zeile or zeile.startswith("#"):
            continue
        teile = [teil.strip() for teil in zeile.split(";")]
        if len(teile) != 3:
            raise SystemExit(f"{QUELLE}:{nummer}: erwartet alt;ziel;hinweis")
        alt, ziel, hinweis = teile
        if not alt.startswith("/") or alt == "/":
            raise SystemExit(f"{QUELLE}:{nummer}: alter Pfad muss mit / beginnen")
        if not (ziel.startswith("/") or ziel.startswith("https://")):
            raise SystemExit(f"{QUELLE}:{nummer}: Ziel muss mit / oder https:// beginnen")
        if alt.rstrip("/") == ziel.split("#", 1)[0].rstrip("/"):
            raise SystemExit(f"{QUELLE}:{nummer}: Selbstabbildung {alt} -> {ziel}")
        if alt in gesehen:
            raise SystemExit(f"{QUELLE}:{nummer}: doppelter alter Pfad {alt}")
        gesehen.add(alt)
        zeilen.append((alt, ziel, hinweis))
    return zeilen


def regel(alt, ziel):
    """Eine exakte RedirectMatch-Regel, mit und ohne Schrägstrich am Ende."""
    muster = re.escape(alt.rstrip("/")) + r"/?$"
    return f"RedirectMatch 301 ^{muster} {ziel}"


def erzeuge():
    weiterleitungen = lies_weiterleitungen()
    teile = [
        "# GHSE – Apache-Konfiguration für www.ghse.de",
        "# Erzeugt von tools/umzug-htaccess.py aus umzug/weiterleitungen.csv.",
        "# Nicht direkt bearbeiten. Nur für den all-inkl-Umzug bestimmt;",
        "# GitHub Pages ignoriert .htaccess und liefert sie nicht aus.",
        "# Die nackte Domain ghse.de läuft auf IServ und wird nicht angefasst.",
        "",
        "<IfModule mod_rewrite.c>",
        "  RewriteEngine On",
        "",
        "  # 1. HTTP -> HTTPS nur für www.ghse.de. Die nackte Domain ghse.de",
        "  #    gehört zu IServ und wird hier absichtlich nicht umgeleitet.",
        "  #    Eine Staging-Adresse wie neu.ghse.de bleibt daneben erreichbar.",
        "  RewriteCond %{HTTP_HOST} ^www\\.ghse\\.de$ [NC]",
        "  RewriteCond %{HTTPS} !=on",
        "  RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L]",
        "</IfModule>",
        "",
        "# --- Alte ghse.de-Pfade: exakte 301-Weiterleitungen ----------------------",
    ]
    for alt, ziel, hinweis in weiterleitungen:
        teile.append(f"# {hinweis}")
        teile.append(regel(alt, ziel))

    teile += [
        "",
        "# --- Presse: nicht einzeln übernommene Meldungen -------------------------",
        "RedirectMatch 301 ^/presse/(.+)$ /news/",
        "",
        "# --- WordPress-Reste und alte Archive -----------------------------------",
        "RedirectMatch 301 ^/(category|tag|author)(/.*)?$ /news/",
        "RedirectMatch 410 ^/(wp-admin|wp-includes|wp-json|wp-content|wp-login\\.php|xmlrpc\\.php)(/|$|\\?)",
        "",
        "# Markierungsdatei des Umzugs nicht ausliefern.",
        "RedirectMatch 404 ^/\\.ghse-staging$",
        "",
        "# --- Sicherheits- und Cache-Kopfzeilen ----------------------------------",
        "<IfModule mod_headers.c>",
        '  Header always set X-Content-Type-Options "nosniff"',
        '  Header always set Referrer-Policy "strict-origin-when-cross-origin"',
        '  Header always set X-Frame-Options "SAMEORIGIN"',
        '  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"',
        "</IfModule>",
        "",
        "<IfModule mod_expires.c>",
        "  ExpiresActive On",
        '  ExpiresByType text/html "access plus 0 seconds"',
        '  ExpiresByType text/css "access plus 1 year"',
        '  ExpiresByType application/javascript "access plus 1 year"',
        '  ExpiresByType font/woff2 "access plus 1 year"',
        '  ExpiresByType image/webp "access plus 1 month"',
        '  ExpiresByType image/svg+xml "access plus 1 month"',
        '  ExpiresByType application/xml "access plus 1 hour"',
        '  ExpiresByType text/plain "access plus 1 hour"',
        "</IfModule>",
        "",
        '<FilesMatch "\\.(css|js|woff2)$">',
        "  <IfModule mod_headers.c>",
        '    Header set Cache-Control "public, max-age=31536000, immutable"',
        "  </IfModule>",
        "</FilesMatch>",
        "",
        "# Fingerprintete Dateien dürfen lange bleiben; HTML bleibt tagesaktuell.",
        "# HSTS bleibt aus: includeSubDomains würde auch ghse.de (IServ) und",
        "# alle Subdomains erfassen. Erst nach einer eigenen Entscheidung setzen.",
        "",
        "<IfModule mod_deflate.c>",
        "  AddOutputFilterByType DEFLATE text/html text/plain text/css text/xml",
        "  AddOutputFilterByType DEFLATE application/xml application/javascript application/json",
        "  AddOutputFilterByType DEFLATE image/svg+xml",
        "</IfModule>",
        "",
        "<IfModule mod_mime.c>",
        "  AddType font/woff2 .woff2",
        "  AddType image/webp .webp",
        "  AddType video/mp4 .mp4",
        "</IfModule>",
        "",
        "AddDefaultCharset UTF-8",
        "DirectoryIndex index.html",
        "ErrorDocument 404 /404.html",
        "",
    ]
    return "\n".join(teile), len(weiterleitungen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, help="Ziel für die .htaccess")
    args = parser.parse_args()
    inhalt, anzahl = erzeuge()
    ziel = Path(args.out)
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(inhalt, encoding="utf-8")
    print(f"{ziel}: {anzahl} exakte Weiterleitungen plus Presse-/Systemregeln")
    return 0


if __name__ == "__main__":
    sys.exit(main())

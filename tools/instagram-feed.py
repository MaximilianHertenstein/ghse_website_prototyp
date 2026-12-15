#!/usr/bin/env python3
"""Erzeugt den öffentlichen Feed-Schnappschuss für GitHub Actions."""

import argparse
import base64
import io
import json
import re
import sys
import textwrap
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from PIL import Image, ImageOps

INSTAGRAM = "https://www.instagram.com"
KONTO = "ghse_emmendingen"
PROFIL = f"{INSTAGRAM}/{KONTO}/embed/"
PROFIL_BASIS = f"{INSTAGRAM}/{KONTO}/"
JINA = "https://r.jina.ai/" + PROFIL
PROFILDATEN = re.compile(r'"contextJSON"\s*:\s*("(?:\\.|[^"\\])*")')
EMOJIS = re.compile(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]+")

KOPFZEILEN = {
    "User-Agent": ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"),
    "Accept": ("text/html,application/xhtml+xml,application/xml;q=0.9,"
               "image/avif,image/webp,*/*;q=0.8"),
    "Accept-Language": "de-DE,de;q=0.9,en;q=0.8",
    "Referer": "https://www.instagram.com/",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Upgrade-Insecure-Requests": "1",
}

ERLAUBTE_HOSTS = ("instagram.com", "cdninstagram.com", "fbcdn.net",
                  "facebook.com")


class AbrufNichtMoeglich(Exception):
    """Profildaten oder Vorschaubilder sind vorübergehend nicht verfügbar."""


class Umleitung(HTTPRedirectHandler):
    """Folgt nur Weiterleitungen zu Instagram/Facebook, nie woandershin."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        host = (urlsplit(newurl).hostname or "").lower()
        if not any(host == h or host.endswith("." + h) for h in ERLAUBTE_HOSTS):
            return None
        return super().redirect_request(req, fp, code, msg, headers, newurl)


HTTP = build_opener(Umleitung())


def laden(url, max_bytes, extra_headers=None):
    kopf = dict(KOPFZEILEN)
    kopf.update(extra_headers or {})
    for versuch in range(3):
        try:
            req = Request(url, headers=kopf)
            with HTTP.open(req, timeout=20) as antwort:
                daten = antwort.read(max_bytes + 1)
            if len(daten) > max_bytes:
                raise ValueError("Instagram-Antwort ist zu groß.")
            return daten
        except HTTPError as fehler:
            if fehler.code not in (429, 500, 502, 503, 504) or versuch == 2:
                raise
        except (URLError, TimeoutError) as fehler:
            # open() verpackt Timeouts in URLError, read() wirft sie direkt.
            if versuch == 2:
                if isinstance(getattr(fehler, "reason", fehler), TimeoutError):
                    raise AbrufNichtMoeglich(
                        f"Zeitüberschreitung bei {urlsplit(url).hostname} nach 3 Versuchen."
                    ) from fehler
                raise
        time.sleep(2 ** versuch)


def neueste_medien(html):
    for fund in PROFILDATEN.finditer(html):
        profil = json.loads(json.loads(fund.group(1))).get("context", {})
        if profil.get("username") != KONTO:
            continue
        medien = {}
        for eintrag in profil["graphql_media"]:
            medium = eintrag["shortcode_media"]
            code = medium["shortcode"]
            if not re.fullmatch(r"[A-Za-z0-9_-]+", code):
                raise ValueError("Ungültige Instagram-Beitragskennung.")
            medien[code] = medium
        if medien:
            return sorted(
                medien.values(),
                key=lambda medium: medium["taken_at_timestamp"],
                reverse=True,
            )[:4]
    if "httpErrorPage" in html or "PolarisErrorRoot" in html:
        raise AbrufNichtMoeglich("Instagram zeigt eine Fehlerseite statt Profildaten.")
    raise AbrufNichtMoeglich(
        f"Keine öffentlichen Beiträge für @{KONTO} im Profil gefunden.")


def hole_medien():
    fehler = []
    # GitHub-Actions-IPs werden von Instagram regelmäßig blockiert. Der
    # öffentliche Jina-Reader holt dieselbe Embed-Seite von einer anderen
    # Adresse und liefert sie als HTML zurück.
    versuche = (
        (PROFIL, None),
        (PROFIL_BASIS, None),
        (JINA, {"x-respond-with": "html"}),
    )
    for url, extra in versuche:
        try:
            html = laden(url, 2 * 1024 * 1024, extra).decode("utf-8", "ignore")
            return neueste_medien(html)
        except (HTTPError, URLError, OSError, ValueError,
                AbrufNichtMoeglich) as fehler_obj:
            fehler.append(f"{url}: {fehler_obj}")
    raise AbrufNichtMoeglich("; ".join(fehler))


def vorschaubild(url):
    adresse = urlsplit(url)
    host = adresse.hostname or ""
    if adresse.scheme != "https" or not host.endswith((".cdninstagram.com", ".fbcdn.net")):
        raise ValueError("Das Vorschaubild liegt nicht auf einem Instagram-Bildserver.")
    daten = laden(url, 6 * 1024 * 1024)
    with Image.open(io.BytesIO(daten)) as quelle:
        bild = ImageOps.exif_transpose(quelle).convert("RGB")
        bild.thumbnail((600, 750), Image.Resampling.LANCZOS)
        ausgabe = io.BytesIO()
        bild.save(ausgabe, "WEBP", quality=78, method=5)
    return "data:image/webp;base64," + base64.b64encode(ausgabe.getvalue()).decode("ascii")


def beitrag(medium):
    zeilen = medium.get("edge_media_to_caption", {}).get("edges", [])
    text = zeilen[0]["node"]["text"] if zeilen else ""
    kurztext = re.sub(r"\s+", " ", EMOJIS.sub("", text.split("\n", 1)[0])).strip()
    video = medium.get("is_video") is True
    text = textwrap.shorten(kurztext, width=100, placeholder=" …") or (
        "Video auf Instagram" if video else "Beitrag auf Instagram"
    )
    alternativtext = medium.get("accessibility_caption") or (
        f"Instagram-Beitrag von @{KONTO}: {text}"
    )
    return {
        "url": f"{INSTAGRAM}/p/{medium['shortcode']}/",
        "bild": vorschaubild(medium["display_url"]),
        "bildAlt": textwrap.shorten(alternativtext, width=220, placeholder=" …"),
        "text": text,
        "video": video,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vorher", type=Path, required=True)
    parser.add_argument("--ausgabe", type=Path, required=True)
    args = parser.parse_args()

    try:
        posts = [beitrag(medium) for medium in hole_medien()]
        vorher = args.vorher.read_text(encoding="utf-8") if args.vorher.is_file() else ""
        if vorher and json.loads(vorher).get("beitraege") == posts:
            args.ausgabe.write_text(vorher, encoding="utf-8")
        else:
            feed = {"stand": datetime.now(timezone.utc).isoformat(timespec="seconds"), "beitraege": posts}
            args.ausgabe.write_text(json.dumps(feed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except AbrufNichtMoeglich as fehler:
        print(f"Instagram-Abruf nicht möglich: {fehler}", file=sys.stderr)
        return 2
    except (URLError, OSError, ValueError, KeyError, TypeError) as fehler:
        print(f"Instagram-Feed konnte nicht aktualisiert werden: {fehler}", file=sys.stderr)
        return 1
    print(f"{len(posts)} Instagram-Beiträge für den Feed geprüft.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Prüft Download-Einträge gegen die tatsächlichen Dateien.

Geprüft wird:

  * die Datei aus dem Front-Matter existiert unter `assets/downloads/`,
  * der Pfad bleibt im Download-Verzeichnis,
  * eine angegebene Seitenzahl stimmt mit der PDF überein,
  * eine angegebene ZIP-Anzahl PDF-Dateien stimmt mit dem Archiv überein,
  * ein als Word-Dokument bezeichneter Eintrag zeigt auf .doc/.docx.

Aufruf:
    python3 qa/download_guard.py
"""
from __future__ import annotations

import logging
import re
import sys
import zipfile
from pathlib import Path

import yaml
from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "downloads"
ASSETS = ROOT / "assets"


def erwartete_seiten(text: str) -> int | None:
    treffer = re.search(r"\((\d+)\s*Seiten?\)", text or "")
    return int(treffer.group(1)) if treffer else None


def erwartete_zip_pdfs(text: str) -> int | None:
    treffer = re.search(r"\(ZIP-Archiv mit (\d+)\s*PDF-Dateien?\)", text or "")
    return int(treffer.group(1)) if treffer else None


def tatsaechliche_seiten(path: Path) -> int | None:
    if path.suffix.lower() == ".pdf":
        return len(PdfReader(str(path)).pages)
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archiv:
            return sum(1 for name in archiv.namelist()
                       if name.lower().endswith(".pdf"))
    return None


def pruefe_datei(md: Path) -> list[str]:
    fehler = []
    roh = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", roh, flags=re.S)
    if not m:
        return [f"{md.relative_to(ROOT)}: Front-Matter fehlt"]
    try:
        daten = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as fehler_obj:
        return [f"{md.relative_to(ROOT)}: YAML-Fehler: {fehler_obj}"]
    beschreibung = str(daten.get("beschreibung") or "")
    datei = str(daten.get("datei") or "")
    if not datei:
        return [f"{md.relative_to(ROOT)}: datei fehlt"]
    if not datei.startswith("/downloads/"):
        fehler.append(f"{md.relative_to(ROOT)}: datei muss unter "
                      f"/downloads/ liegen: {datei}")
        return fehler
    ziel = (ASSETS / datei.lstrip("/")).resolve()
    download_dir = (ASSETS / "downloads").resolve()
    if download_dir not in ziel.parents and ziel != download_dir:
        fehler.append(f"{md.relative_to(ROOT)}: Pfad verlässt "
                      f"assets/downloads: {datei}")
        return fehler
    if not ziel.is_file():
        fehler.append(f"{md.relative_to(ROOT)}: Datei fehlt: {datei}")
        return fehler

    if "Word-Dokument" in beschreibung and ziel.suffix.lower() not in (".doc", ".docx"):
        fehler.append(f"{md.relative_to(ROOT)}: Word-Dokument erwartet, "
                      f"Datei ist {ziel.suffix}")
    soll = erwartete_seiten(beschreibung)
    if soll is not None:
        ist = tatsaechliche_seiten(ziel)
        if ist is None:
            fehler.append(f"{md.relative_to(ROOT)}: Seitenzahl angegeben, "
                          f"Dateityp {ziel.suffix} hat keine Seiten")
        elif ist != soll:
            fehler.append(f"{md.relative_to(ROOT)}: {soll} Seiten angegeben, "
                          f"Datei hat {ist}")
    soll_zip = erwartete_zip_pdfs(beschreibung)
    if soll_zip is not None:
        ist = tatsaechliche_seiten(ziel)
        if ist is None:
            fehler.append(f"{md.relative_to(ROOT)}: ZIP-Anzahl angegeben, "
                          f"Datei ist {ziel.suffix}")
        elif ist != soll_zip:
            fehler.append(f"{md.relative_to(ROOT)}: {soll_zip} PDFs angegeben, "
                          f"Archiv enthält {ist}")
    return fehler


def main() -> int:
    dateien = sorted(CONTENT.glob("*.md"))
    dateien = [p for p in dateien if p.name != "_index.md"]
    fehler = []
    for md in dateien:
        fehler.extend(pruefe_datei(md))
    print(f"Download-Einträge: {len(dateien)}")
    print(f"Fehler:            {len(fehler)}")
    for eintrag in fehler:
        print("  " + eintrag)
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())

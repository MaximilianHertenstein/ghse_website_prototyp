#!/usr/bin/env python3
"""Schutzprüfung für alle bestehenden Gestaltungsvarianten.

Vergleicht jede Datei unter `assets/`, `layouts/`, `content/` und `static/`
mit dem eingefrorenen Stand in `qa/theme-baseline.json`.

Aufruf:
    python3 qa/theme-guard.py              # prüfen
    python3 qa/theme-guard.py --neu        # Schutzstand neu schreiben

Exit 1, sobald eine Datei fehlt oder sich inhaltlich ändert.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent
BASELINE = Path(__file__).resolve().parent / "theme-baseline.json"
ORDNER = ("assets", "layouts", "content", "static")


def dateien():
    for ordner in ORDNER:
        basis = BASIS / ordner
        if not basis.is_dir():
            continue
        for pfad in sorted(basis.rglob("*")):
            if pfad.is_file() and ".git" not in pfad.parts:
                yield str(pfad.relative_to(BASIS))


def sha(pfad):
    return hashlib.sha256((BASIS / pfad).read_bytes()).hexdigest()


def snapshot():
    daten = {
        "base": subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=BASIS, check=True, capture_output=True, text=True,
        ).stdout.strip(),
        "files": {pfad: sha(pfad) for pfad in dateien()},
    }
    BASELINE.write_text(json.dumps(daten, indent=1, sort_keys=True) + "\n",
                        encoding="utf-8")
    print(f"Schutzstand {daten['base']} geschrieben: {len(daten['files'])} Dateien")


def main():
    daten = json.loads(BASELINE.read_text(encoding="utf-8"))
    fehler = []
    for pfad, soll in daten["files"].items():
        ziel = BASIS / pfad
        if not ziel.exists():
            fehler.append(f"fehlt: {pfad}")
        elif sha(pfad) != soll:
            fehler.append(f"geändert: {pfad}")
    print(f"Schutzstand {daten['base']}: {len(daten['files'])} Dateien geprüft")
    if fehler:
        print(f"Abweichungen: {len(fehler)}")
        for eintrag in fehler:
            print(f"  {eintrag}")
        sys.exit(1)
    print("Alle geschützten Dateien sind unverändert.")


if __name__ == "__main__":
    if "--neu" in sys.argv:
        snapshot()
    else:
        main()

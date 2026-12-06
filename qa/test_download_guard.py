#!/usr/bin/env python3
"""Tests für qa/download_guard.py – ohne Netz."""
import contextlib
import io
import tempfile
import unittest
import zipfile
from pathlib import Path

from pypdf import PdfWriter

import download_guard as dg


class SeitenTest(unittest.TestCase):
    def test_seitenangaben(self):
        self.assertEqual(dg.erwartete_seiten("... (3 Seiten)"), 3)
        self.assertEqual(dg.erwartete_seiten("... (1 Seite)"), 1)
        self.assertIsNone(dg.erwartete_seiten("... (Word-Dokument)"))

    def test_zip_angabe(self):
        self.assertEqual(
            dg.erwartete_zip_pdfs("... (ZIP-Archiv mit 9 PDF-Dateien)"), 9)
        self.assertIsNone(dg.erwartete_zip_pdfs("... (3 Seiten)"))

    def test_pdf_seiten(self):
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "test.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=10, height=10)
            writer.add_blank_page(width=10, height=10)
            with pfad.open("wb") as datei:
                writer.write(datei)
            self.assertEqual(dg.tatsaechliche_seiten(pfad), 2)

    def test_zip_pdf_anzahl(self):
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "test.zip"
            with zipfile.ZipFile(pfad, "w") as archiv:
                archiv.writestr("a.pdf", b"")
                archiv.writestr("b.pdf", b"")
                archiv.writestr("hinweis.txt", b"")
            self.assertEqual(dg.tatsaechliche_seiten(pfad), 2)


class BestandTest(unittest.TestCase):
    def test_echte_downloads(self):
        with contextlib.redirect_stdout(io.StringIO()):
            fehler = dg.main()
        self.assertEqual(fehler, 0)


if __name__ == "__main__":
    unittest.main()

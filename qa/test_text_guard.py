#!/usr/bin/env python3
"""Tests für qa/text_guard.py – ohne Netz und ohne echte Inhalte."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import text_guard as tg


class NormalisierungTest(unittest.TestCase):
    def test_umlaute_und_satzzeichen(self):
        self.assertEqual(
            tg.norm_words("Schüler*innen – Größe, Straße!"),
            ["schueler", "innen", "groesse", "strasse"],
        )

    def test_norm_text_stabil(self):
        self.assertEqual(tg.norm_text("Die  GHSE!"), "die ghse")
        self.assertEqual(tg.norm_text("die ghse"), "die ghse")


class HtmlTest(unittest.TestCase):
    def test_navigation_und_skripte_fliegen_raus(self):
        text = tg.html_text(
            "<html><head><title>Titel</title><script>alert(1)</script></head>"
            "<body><nav>Menü</nav><p>Inhalt</p><footer>Fuß</footer></body></html>"
        )
        self.assertIn("Inhalt", text)
        self.assertIn("Titel", text)
        self.assertNotIn("Menü", text)
        self.assertNotIn("Fuß", text)
        self.assertNotIn("alert", text)


class SaetzeTest(unittest.TestCase):
    def test_saetze_und_markdown(self):
        saetze = list(tg._saetze("- **Erster Satz.** Zweiter Satz!\n# Titel"))
        self.assertEqual(saetze, ["Erster Satz.", "Zweiter Satz!", "Titel"])

    def test_markdown_bilder_zaehlen_nicht_als_text(self):
        saetze = list(tg._saetze(
            "Vor dem Bild. ![Ein Alt-Text, der nicht zählt](/bilder/a.webp) Danach."
        ))
        self.assertEqual(saetze, ["Vor dem Bild.", "Danach."])

    def test_markdown_bild_titel_zaehlt_nicht(self):
        saetze = list(tg._saetze(
            '![Breites Bild](/bilder/a.webp "voll") Nur dieser Satz bleibt.'
        ))
        self.assertEqual(saetze, ["Nur dieser Satz bleibt."])

    def test_yaml_skippt_bilder_und_urls(self):
        aus = []
        tg._yaml_texte({
            "titel": "Sichtbar",
            "url": "https://example.org",
            "bild": "/bilder/a.webp",
            "bildAlt": "Alt",
            "name": "Team",
        }, "", aus)
        self.assertEqual(aus, [("titel", "Sichtbar"), ("name", "Team")])


class TrefferTest(unittest.TestCase):
    def setUp(self):
        self.docs = [{
            "label": "Quelle",
            "text": "Die Schule hat 24 Fachschaften und viele Schueler.",
        }]
        self.index3, self.index4 = tg.baue_index(self.docs)

    def test_exakt(self):
        score, lang, label, _ = tg.bester_treffer(
            "Die Schule hat 24 Fachschaften und viele Schueler.",
            self.docs, self.index3, self.index4)
        self.assertEqual(score, 1.0)
        self.assertIn("Quelle", label)

    def test_fuzzy(self):
        score, _, _, _ = tg.bester_treffer(
            "Die Schule hat 24 Fachschaften und viele Schuelerinnen.",
            self.docs, self.index3, self.index4)
        self.assertGreater(score, 0.8)

    def test_fremder_satz(self):
        score, _, _, _ = tg.bester_treffer(
            "Ein voellig neuer Satz ohne jede Quelle.",
            self.docs, self.index3, self.index4)
        self.assertLess(score, 0.5)


class FaktenTest(unittest.TestCase):
    def test_zahlen_mail_und_telefon(self):
        fakten = tg.extrahiere_fakten(
            "24 Fachschaften, Abitur 2026, mail@example.org, 07641/465-100")
        self.assertIn("24", fakten)
        self.assertIn("2026", fakten)
        self.assertIn("mail@example.org", fakten)
        self.assertTrue(any("07641" in f for f in fakten))

    def test_seitenzahl_und_telefonbestandteile_sind_keine_fakten(self):
        fakten = tg.extrahiere_fakten(
            "Telefon 07641/465 151 (3 Seiten), 850 Stunden")
        self.assertIn("850", fakten)
        self.assertNotIn("151", fakten)
        self.assertNotIn("3", fakten)
        self.assertNotIn("465", fakten)


class BestandTest(unittest.TestCase):
    def test_quellen_und_freigaben_lesbar(self):
        self.assertGreater(len(tg.lade_quellen()), 100)
        self.assertGreater(len(tg.lade_freigaben()), 100)
        self.assertTrue(tg.FAKTEN.exists())
        self.assertGreater(len(tg.lade_datei_freigaben()), 0)


class BildnachweisTest(unittest.TestCase):
    def test_bildhash_bindet_freigabe(self):
        gut = {
            "content/smv.md": {
                "bild": "static/bilder/smv-folie.webp",
                "sha256": "b9132a5bb172d864c52ca09292b1e0de26f52dedfa754b78e205b3ea457fe079",
            }
        }
        schlecht = {
            "content/smv.md": {
                "bild": "static/bilder/smv-folie.webp",
                "sha256": "0" * 64,
            }
        }
        self.assertEqual(tg.datei_freigabe_fehler(gut), [])
        self.assertEqual(len(tg.datei_freigabe_fehler(schlecht)), 1)


class PruefungTest(unittest.TestCase):
    def _inhalt(self, text):
        ordner = tempfile.TemporaryDirectory()
        pfad = Path(ordner.name) / "seite.md"
        pfad.write_text(text, encoding="utf-8")
        self.addCleanup(ordner.cleanup)
        return Path(ordner.name)

    def test_ungedeckter_satz_faellt_durch(self):
        ordner = self._inhalt(
            "---\ntitle: \"Quelle\"\ndescription: \"Kurzbeschreibung\"\n---\n"
            "Die Schule hat 24 Fachschaften.\n"
            "Ein erfundener Satz ohne Quelle.\n"
        )
        docs = [{"label": "Quelle",
                 "text": "Die Schule hat 24 Fachschaften."}]
        ausgabe = io.StringIO()
        with contextlib.redirect_stdout(ausgabe):
            fehler = tg.pruefe(docs, content_dir=ordner, freigaben={},
                               bekannte_fakten={"24"})
        self.assertEqual(fehler, 1)
        self.assertIn("Ein erfundener Satz ohne Quelle.", ausgabe.getvalue())

    def test_freigabe_erlaubt_neuen_satz(self):
        ordner = self._inhalt(
            "---\ntitle: \"Quelle\"\n---\n"
            "Ein erfundener Satz ohne Quelle.\n"
        )
        docs = [{"label": "Quelle", "text": "Die Schule hat 24 Fachschaften."}]
        freigaben = {tg.norm_text("Ein erfundener Satz ohne Quelle."): "test"}
        with contextlib.redirect_stdout(io.StringIO()):
            fehler = tg.pruefe(docs, content_dir=ordner, freigaben=freigaben,
                               bekannte_fakten=set())
        self.assertEqual(fehler, 0)

    def test_veraltete_freigabe_faellt_auf(self):
        ordner = self._inhalt(
            "---\ntitle: \"Quelle\"\n---\n"
            "Die Schule hat 24 Fachschaften.\n"
        )
        docs = [{"label": "Quelle", "text": "Die Schule hat 24 Fachschaften."}]
        freigaben = {tg.norm_text("Ein alter, nicht mehr benutzter Satz."): "test"}
        with contextlib.redirect_stdout(io.StringIO()):
            fehler = tg.pruefe(docs, content_dir=ordner, freigaben=freigaben,
                               bekannte_fakten={"24"})
        self.assertEqual(fehler, 1)

    def _sechs_freigegebene_einheiten(self):
        ordner = self._inhalt(
            "---\ntitle: \"Titel\"\ndescription: \"Beschreibung\"\n---\n"
            "Erster freigegebener Satz ohne Quelle.\n"
            "Zweiter freigegebener Satz ohne Quelle.\n"
            "Dritter freigegebener Satz ohne Quelle.\n"
            "Vierter freigegebener Satz ohne Quelle.\n"
            "Fuenfter freigegebener Satz ohne Quelle.\n"
            "Sechster freigegebener Satz ohne Quelle.\n"
        )
        texte = [
            "Titel", "Beschreibung",
            "Erster freigegebener Satz ohne Quelle.",
            "Zweiter freigegebener Satz ohne Quelle.",
            "Dritter freigegebener Satz ohne Quelle.",
            "Vierter freigegebener Satz ohne Quelle.",
            "Fuenfter freigegebener Satz ohne Quelle.",
            "Sechster freigegebener Satz ohne Quelle.",
        ]
        freigaben = {tg.norm_text(t): "test" for t in texte}
        return ordner, freigaben

    def test_seite_ohne_quelle_faellt_auf(self):
        ordner, freigaben = self._sechs_freigegebene_einheiten()
        docs = [{"label": "Quelle", "text": "Ein voellig anderer Quellentext."}]
        with contextlib.redirect_stdout(io.StringIO()):
            fehler = tg.pruefe(docs, content_dir=ordner, freigaben=freigaben,
                               datei_freigaben={}, bekannte_fakten=set())
        self.assertEqual(fehler, 1)

    def test_seite_ohne_quelle_mit_dateifreigabe_ok(self):
        ordner, freigaben = self._sechs_freigegebene_einheiten()
        docs = [{"label": "Quelle", "text": "Ein voellig anderer Quellentext."}]
        datei = str(Path(ordner) / "seite.md")
        with contextlib.redirect_stdout(io.StringIO()):
            fehler = tg.pruefe(
                docs, content_dir=ordner, freigaben=freigaben,
                datei_freigaben={datei: "Transkription aus einem Bild"},
                bekannte_fakten=set())
        self.assertEqual(fehler, 0)

    def test_freigabe_ohne_fakt_ist_kein_freibrief(self):
        ordner = self._inhalt(
            "---\ntitle: \"Quelle\"\n---\n"
            "Die Schule hat 25 Fachschaften.\n"
        )
        docs = [{"label": "Quelle", "text": "Die Schule hat 24 Fachschaften."}]
        freigaben = {tg.norm_text("Die Schule hat 25 Fachschaften."): "test"}
        with contextlib.redirect_stdout(io.StringIO()):
            fehler = tg.pruefe(docs, content_dir=ordner, freigaben=freigaben,
                               bekannte_fakten={"24"})
        self.assertEqual(fehler, 1)


if __name__ == "__main__":
    unittest.main()

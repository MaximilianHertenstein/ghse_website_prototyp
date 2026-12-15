"""Instagram-Abruf mit simulierten Lesetimeouts, ohne Netz."""
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

skript = Path(__file__).resolve().parents[1] / "tools" / "instagram-feed.py"
spec = importlib.util.spec_from_file_location("instagram_feed", skript)
feed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(feed)


class InstagramTest(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(feed.time, "sleep"))
        http = self.enterContext(patch.object(feed.HTTP, "open"))
        self.read = http.return_value.__enter__.return_value.read

    def test_lesetimeout_dann_erfolg(self):
        self.read.side_effect = [TimeoutError("The read operation timed out"), b"ok"]
        self.assertEqual(feed.laden(feed.PROFIL, 100), b"ok")

    def test_bild_timeout_verwirft_unvollstaendigen_feed(self):
        medium = {"shortcode": "test", "display_url": "https://test.cdninstagram.com/bild"}
        self.enterContext(patch.object(feed, "hole_medien", return_value=[medium]))
        ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        alt, neu = ordner / "alt.json", ordner / "neu.json"
        alt.write_text('{"beitraege": [{"text": "vorher"}]}', encoding="utf-8")
        self.enterContext(patch.object(sys, "argv", [
            str(skript), "--vorher", str(alt), "--ausgabe", str(neu),
        ]))
        for fehler in (TimeoutError("The read operation timed out"), URLError(TimeoutError())):
            with self.subTest(fehler=fehler), patch.object(sys, "stderr", io.StringIO()) as log:
                self.read.reset_mock()
                self.read.side_effect = fehler
                self.assertEqual(feed.main(), 2)
                self.assertEqual(self.read.call_count, 3)
                self.assertIn("Zeitüberschreitung bei test.cdninstagram.com", log.getvalue())
                self.assertFalse(neu.exists())

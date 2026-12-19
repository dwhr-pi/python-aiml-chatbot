"""Run with python -m unittest test_addon."""
import json
from pathlib import Path
import unittest
from unittest.mock import Mock
import xml.etree.ElementTree as ET

from safe_respond import safe_respond

ROOT = Path(__file__).resolve().parent


class AddonTests(unittest.TestCase):
    def test_manifest(self):
        paths = [node.text.strip() for node in ET.parse(ROOT / "std-startup.aiml").iter("learn")]
        self.assertEqual(len(paths), len(set(paths)))
        for path in paths:
            self.assertTrue((ROOT / path).is_file(), path)

    def test_generation_summary(self):
        summary = json.loads((ROOT / "generation_summary.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["source"], "last-fortress-underground-wiki")
        self.assertGreater(summary["article_categories"], 0)
        for lang in ("de", "en"):
            name = f"last_fortress_underground-{lang}.aiml"
            path = ROOT / f"standard-{lang}" / "last_fortress_underground" / name
            categories = ET.parse(path).findall("category")
            self.assertEqual(len(categories), summary["aiml_categories"])
            for category in categories:
                self.assertTrue(category.findtext("pattern", "").strip())
                self.assertTrue("".join(category.find("template").itertext()).strip())

    def test_bad_inputs(self):
        kernel = Mock()
        for value in (None, "", "   "):
            self.assertTrue(safe_respond(kernel, value))
        kernel.respond.assert_not_called()
        kernel.respond.return_value = " "
        self.assertIn("keine passende Antwort", safe_respond(kernel, "Hallo"))
        kernel.respond.side_effect = RuntimeError("internal")
        self.assertNotIn("internal", safe_respond(kernel, "Hallo", "test"))
        kernel._deleteSession.assert_called_once_with("test")

    def test_session_and_math(self):
        kernel = Mock()
        kernel.respond.return_value = " 4 "
        self.assertEqual(safe_respond(kernel, "2+2", "abc"), "4")
        kernel.respond.assert_called_once_with("WAS IST 2 plus 2", "abc")

import re
import unittest

from helpers import DATA, load_json

CATEGORIES = {"unproven_superlative", "filler", "jargon", "sales_pressure"}


def flagged(entry, text):
    """Reference matcher, as documented in banned-phrases.json 'matching'."""
    flags = re.IGNORECASE | re.UNICODE
    spans = [m.span() for pattern in entry.get("exceptions", []) for m in re.finditer(pattern, text, flags)]
    for match in re.finditer(entry["pattern"], text, flags):
        start, end = match.span()
        if not any(s <= start and end <= e for s, e in spans):
            return True
    return False


class BannedPhrasesTest(unittest.TestCase):
    def setUp(self):
        self.data = load_json(DATA, "banned-phrases.json")

    def entries(self):
        for lang, items in self.data["phrases"].items():
            for item in items:
                yield lang, item

    def test_languages_and_counts(self):
        self.assertEqual(set(self.data["phrases"]), {"en", "es"})
        for lang, items in self.data["phrases"].items():
            self.assertGreaterEqual(len(items), 30, lang)

    def test_every_entry_is_complete(self):
        ids = set()
        for lang, item in self.entries():
            with self.subTest(id=item.get("id")):
                self.assertTrue(item["id"].startswith(lang + "-"))
                self.assertNotIn(item["id"], ids)
                ids.add(item["id"])
                self.assertIn(item["category"], CATEGORIES)
                self.assertIn(item["severity"], {"error", "warning"})
                for key in ("phrase", "pattern", "suggestion", "example"):
                    self.assertTrue(item[key].strip(), key)
                re.compile(item["pattern"])
                for pattern in item.get("exceptions", []):
                    re.compile(pattern)

    def test_examples_are_flagged(self):
        for _lang, item in self.entries():
            with self.subTest(id=item["id"]):
                self.assertTrue(flagged(item, item["example"]), item["example"])

    def test_not_flagged_examples(self):
        for _lang, item in self.entries():
            for text in item.get("not_flagged", []):
                with self.subTest(id=item["id"], text=text):
                    self.assertFalse(flagged(item, text))

    def test_real_titles_are_not_flagged(self):
        clean = {
            "en": ["Team Leader at Northwind Parcel (fictional).", "I lead the finance team.", "Leading indicators improved."],
            "es": ["Líder de equipo en Lumen Ledger (ficticia).", "Lidero el equipo de finanzas.", "Prefiero el pan integral."],
        }
        for lang, texts in clean.items():
            for text in texts:
                hits = [i["id"] for i in self.data["phrases"][lang] if flagged(i, text)]
                with self.subTest(text=text):
                    self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()

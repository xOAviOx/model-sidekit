import unicodedata
import unittest

from reference import find, records, related


class ReferenceTests(unittest.TestCase):
    def test_normalization(self):
        chars = set()
        for row in records():
            char = row["character"]
            self.assertNotIn(char, chars)
            chars.add(char)
            self.assertEqual(row["name"], unicodedata.name(char))
            self.assertEqual(row["nfd"], unicodedata.normalize("NFD", char))
            self.assertEqual(row["nfc"], unicodedata.normalize("NFC", row["nfd"]))
            self.assertEqual(
                row["utf8_bytes"], [len(v.encode()) for v in (char, row["nfd"])]
            )
        self.assertEqual(len(chars), 1064)

    def test_queries(self):
        by_point = list(find("U+00E9"))
        self.assertEqual(by_point, list(find("e\u0301")))
        self.assertEqual(by_point[0]["character"], "é")
        self.assertIn(by_point[0], list(find("latin small acute")))

    def test_acute(self):
        rows = list(related("U+0301"))
        self.assertEqual(rows, list(related("́")))
        self.assertIn("é", [r["character"] for r in rows])
        self.assertTrue(all("\u0301" in r["nfd"][1:] for r in rows))

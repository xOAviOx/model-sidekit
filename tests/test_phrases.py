import unittest

from tools import phrases


class TestPhrases(unittest.TestCase):
    def test_tokens(self):
        result = phrases.tokens("Hi hi Bob")
        self.assertEqual(result, ["hi", "hi", "bob"])

    def test_bigrams(self):
        result = phrases.bigrams("Hi hi Bob")
        self.assertEqual(result, {"hi hi": 1, "hi bob": 1})

    def test_trigrams(self):
        result = phrases.trigrams("Hi hi Bob")
        self.assertEqual(result, ["hi hi bob"])

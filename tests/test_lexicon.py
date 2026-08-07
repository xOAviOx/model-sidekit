import unittest

from tools import lexicon


class TestLexicon(unittest.TestCase):
    def test_frequency(self):
        result = lexicon.frequency(["a b", "b b"])
        self.assertEqual(result, {"a": 1, "b": 2})

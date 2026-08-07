import unittest

from tools import lexicon


class TestLexicon(unittest.TestCase):
    def test_frequency(self):
        result = lexicon.frequency(["a b", "b b"])
        self.assertEqual(result, {"a": 1, "b": 2})

    def test_idf(self):
        result = lexicon.idf(["a b", "b b"])
        self.assertEqual(result, {"a": 1.4054651081081644, "b": 1})

    def test_tfidf(self):
        result = lexicon.tfidf(["a b", "b b"])
        self.assertEqual(result, [{"a": 1.4054651081081644, "b": 1}, {"b": 2}])

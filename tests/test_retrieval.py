import unittest

from tools import retrieval


class TestRetrieval(unittest.TestCase):
    def test_scores(self):
        result = retrieval.scores({"query": "a b", "docs": ["a", "b a", "c"]})
        self.assertEqual(len(result), 3)
        for value, target in zip(result, [0.5, 1, 0], strict=True):
            self.assertAlmostEqual(value, target)

    def test_rank(self):
        result = retrieval.rank({"query": "a b", "docs": ["a", "b a", "c"]})
        self.assertEqual(result, [1, 0])

    def test_best(self):
        result = retrieval.best({"query": "a b", "docs": ["a", "b a", "c"]})
        self.assertEqual(result, "b a")

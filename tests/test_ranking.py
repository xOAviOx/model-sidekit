import unittest

from tools import ranking


class TestRanking(unittest.TestCase):
    def test_reciprocal(self):
        result = ranking.reciprocal([0, 1, 1])
        self.assertAlmostEqual(result, 0.5)

    def test_dcg(self):
        result = ranking.dcg([0, 1, 1])
        self.assertAlmostEqual(result, 1.1309297535714575)

    def test_ndcg(self):
        result = ranking.ndcg([0, 1, 1])
        self.assertAlmostEqual(result, 0.6934264036172708)

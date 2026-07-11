import unittest

from tools import ranking


class TestRanking(unittest.TestCase):
    def test_reciprocal(self):
        result = ranking.reciprocal([0, 1, 1])
        self.assertAlmostEqual(result, 0.5)

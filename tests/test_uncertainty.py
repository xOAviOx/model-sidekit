import unittest

from tools import uncertainty


class TestUncertainty(unittest.TestCase):
    def test_entropy(self):
        result = uncertainty.entropy([1, 1])
        self.assertEqual(result, 1)

    def test_perplexity(self):
        result = uncertainty.perplexity([1, 1])
        self.assertEqual(result, 2)

    def test_gini(self):
        result = uncertainty.gini([1, 1])
        self.assertAlmostEqual(result, 0.5)

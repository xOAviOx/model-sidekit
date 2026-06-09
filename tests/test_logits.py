import unittest

from tools import logits


class TestLogits(unittest.TestCase):
    def test_softmax(self):
        result = logits.softmax([1000, 1000])
        self.assertEqual(len(result), 2)
        for value, target in zip(result, [0.5, 0.5], strict=True):
            self.assertAlmostEqual(value, target)

    def test_winner(self):
        result = logits.winner([1000, 1000])
        self.assertEqual(result, 0)

    def test_margin(self):
        result = logits.margin([1000, 1000])
        self.assertEqual(result, 0)

import unittest

from tools import labels


class TestLabels(unittest.TestCase):
    def test_counts(self):
        result = labels.counts(["a", "b", "a", "a"])
        self.assertEqual(result, {"a": 3, "b": 1})

    def test_weights(self):
        result = labels.weights(["a", "b", "a", "a"])
        self.assertEqual(result, {"a": 2 / 3, "b": 2})

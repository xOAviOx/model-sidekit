import unittest

from tools import encoding


class TestEncoding(unittest.TestCase):
    def test_vocabulary(self):
        result = encoding.vocabulary(["b", "a", "b"])
        self.assertEqual(result, {"a": 0, "b": 1})

    def test_ordinal(self):
        result = encoding.ordinal(["b", "a", "b"])
        self.assertEqual(result, [1, 0, 1])

    def test_one_hot(self):
        result = encoding.one_hot(["b", "a", "b"])
        self.assertEqual(result, [[0, 1], [1, 0], [0, 1]])

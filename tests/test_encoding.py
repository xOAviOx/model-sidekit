import unittest

from tools import encoding


class TestEncoding(unittest.TestCase):
    def test_vocabulary(self):
        result = encoding.vocabulary(["b", "a", "b"])
        self.assertEqual(result, {"a": 0, "b": 1})

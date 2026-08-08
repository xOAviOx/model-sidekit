import unittest

from tools import chunks


class TestChunks(unittest.TestCase):
    def test_spans(self):
        result = chunks.spans({"text": "a b c d", "size": 3, "overlap": 2})
        self.assertEqual(result, [[0, 3], [1, 4]])

    def test_split(self):
        result = chunks.split({"text": "a b c d", "size": 3, "overlap": 2})
        self.assertEqual(result, ["a b c", "b c d"])

    def test_overhead(self):
        result = chunks.overhead({"text": "a b c d", "size": 3, "overlap": 2})
        self.assertEqual(result, 2)

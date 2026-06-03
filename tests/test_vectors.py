import unittest

from tools import vectors


class TestVectors(unittest.TestCase):
    def test_dot(self):
        result = vectors.dot([[1, 2], [3, 4]])
        self.assertEqual(result, 11)

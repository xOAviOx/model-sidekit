import unittest

from tools import vectors


class TestVectors(unittest.TestCase):
    def test_dot(self):
        result = vectors.dot([[1, 2], [3, 4]])
        self.assertEqual(result, 11)

    def test_distance(self):
        result = vectors.distance([[1, 2], [3, 4]])
        self.assertAlmostEqual(result, 2.8284271247461903)

import unittest

from tools import vectors


class TestVectors(unittest.TestCase):
    def test_dot(self):
        result = vectors.dot([[1, 2], [3, 4]])
        self.assertEqual(result, 11)

    def test_distance(self):
        result = vectors.distance([[1, 2], [3, 4]])
        self.assertAlmostEqual(result, 2.8284271247461903)

    def test_cosine(self):
        result = vectors.cosine([[1, 2], [3, 4]])
        self.assertAlmostEqual(result, 0.9838699100999074)

    def test_unit(self):
        result = vectors.unit([3, 4])
        self.assertEqual(len(result), 2)
        for value, target in zip(result, [0.6, 0.8], strict=True):
            self.assertAlmostEqual(value, target)

    def test_l1(self):
        result = vectors.l1([3, 4])
        self.assertEqual(result, 7)

    def test_peak(self):
        result = vectors.peak([3, 4])
        self.assertEqual(result, 1)

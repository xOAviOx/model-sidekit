import unittest

from tools import binary


class TestBinary(unittest.TestCase):
    def test_matrix(self):
        result = binary.matrix([[0, 1], [1, 1], [1, 0], [0, 0]])
        self.assertEqual(result, [[1, 1], [1, 1]])

    def test_precision(self):
        result = binary.precision([[0, 1], [1, 1], [1, 0], [0, 0]])
        self.assertAlmostEqual(result, 0.5)

    def test_recall(self):
        result = binary.recall([[0, 1], [1, 1], [1, 0], [0, 0]])
        self.assertAlmostEqual(result, 0.5)

    def test_f1(self):
        result = binary.f1([[1, 1], [1, 0], [0, 0]])
        self.assertAlmostEqual(result, 2 / 3)

    def test_specificity(self):
        result = binary.specificity([[1, 1], [1, 0], [0, 0]])
        self.assertEqual(result, 1)

    def test_accuracy(self):
        result = binary.accuracy([[1, 1], [1, 0], [0, 0]])
        self.assertAlmostEqual(result, 2 / 3)

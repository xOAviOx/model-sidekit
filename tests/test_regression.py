import unittest

from tools import regression


class TestRegression(unittest.TestCase):
    def test_mae(self):
        result = regression.mae([[1, 2], [3, 2]])
        self.assertEqual(result, 1)

    def test_rmse(self):
        result = regression.rmse([[1, 2], [3, 2]])
        self.assertEqual(result, 1)

    def test_bias(self):
        result = regression.bias([[1, 2], [3, 2]])
        self.assertEqual(result, 0)

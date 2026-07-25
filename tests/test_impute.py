import unittest

from tools import impute


class TestImpute(unittest.TestCase):
    def test_median(self):
        result = impute.median([None, 1, 3])
        self.assertEqual(result, [2, 1, 3])

    def test_forward(self):
        result = impute.forward([None, 1, 3])
        self.assertEqual(result, [None, 1, 3])

    def test_mask(self):
        result = impute.mask([None, 1, 3])
        self.assertEqual(result, [True, False, False])

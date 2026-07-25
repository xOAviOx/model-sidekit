import unittest

from tools import impute


class TestImpute(unittest.TestCase):
    def test_median(self):
        result = impute.median([None, 1, 3])
        self.assertEqual(result, [2, 1, 3])

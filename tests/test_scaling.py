import unittest

from tools import scaling


class TestScaling(unittest.TestCase):
    def test_minmax(self):
        result = scaling.minmax([1, 2, 3])
        self.assertEqual(len(result), 3)
        for value, target in zip(result, [0, 0.5, 1], strict=True):
            self.assertAlmostEqual(value, target)

    def test_standard(self):
        result = scaling.standard([1, 2, 3])
        self.assertEqual(len(result), 3)
        for value, target in zip(
            result, [-1.224744871391589, 0, 1.224744871391589], strict=True
        ):
            self.assertAlmostEqual(value, target)

    def test_center(self):
        result = scaling.center([1, 2, 3])
        self.assertEqual(result, [-1, 0, 1])

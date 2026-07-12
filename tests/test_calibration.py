import unittest

from tools import calibration


class TestCalibration(unittest.TestCase):
    def test_brier(self):
        result = calibration.brier([[0, 0.5], [1, 0.5]])
        self.assertAlmostEqual(result, 0.25)

    def test_loss(self):
        result = calibration.loss([[0, 0.5], [1, 0.5]])
        self.assertAlmostEqual(result, 0.6931471805599453)

    def test_gap(self):
        result = calibration.gap([[0, 0.5], [1, 0.5]])
        self.assertEqual(result, 0)

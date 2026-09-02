import unittest

from tools import forecast


class TestForecast(unittest.TestCase):
    def test_naive(self):
        result = forecast.naive([1, 3, 5])
        self.assertEqual(result, 5)

    def test_trend(self):
        result = forecast.trend([1, 3, 5])
        self.assertEqual(result, 7)

    def test_error(self):
        result = forecast.error([1, 3, 5])
        self.assertEqual(result, 2)

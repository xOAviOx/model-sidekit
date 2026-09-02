import unittest

from tools import forecast


class TestForecast(unittest.TestCase):
    def test_naive(self):
        result = forecast.naive([1, 3, 5])
        self.assertEqual(result, 5)

import unittest

from tools import context


class TestContext(unittest.TestCase):
    def test_capacity(self):
        result = context.capacity(
            {"limit": 100, "system": 10, "output": 20, "messages": [60, 40, 20]}
        )
        self.assertEqual(result, 70)

    def test_overflow(self):
        result = context.overflow(
            {"limit": 100, "system": 10, "output": 20, "messages": [60, 40, 20]}
        )
        self.assertEqual(result, 50)

    def test_retain(self):
        result = context.retain(
            {"limit": 100, "system": 10, "output": 20, "messages": [60, 40, 20]}
        )
        self.assertEqual(result, [40, 20])

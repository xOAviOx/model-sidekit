import unittest

from tools import memory


class TestMemory(unittest.TestCase):
    def test_packed(self):
        result = memory.packed({"params": 1073741824, "bits": 8, "copies": 3})
        self.assertEqual(result, 1073741824)

    def test_gib(self):
        result = memory.gib({"params": 1073741824, "bits": 8, "copies": 3})
        self.assertEqual(result, 1)

    def test_replicas(self):
        result = memory.replicas({"params": 1073741824, "bits": 8, "copies": 3})
        self.assertEqual(result, 3)

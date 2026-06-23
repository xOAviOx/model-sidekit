import unittest

from tools import sampling


class TestSampling(unittest.TestCase):
    def test_temper(self):
        result = sampling.temper({"logits": [2, 2], "temperature": 1, "k": 1, "p": 0.5})
        self.assertEqual(result, [2, 2])

    def test_top_k(self):
        result = sampling.top_k({"logits": [2, 2], "temperature": 1, "k": 1, "p": 0.5})
        self.assertEqual(result, [0])

    def test_nucleus(self):
        result = sampling.nucleus(
            {"logits": [2, 2], "temperature": 1, "k": 1, "p": 0.5}
        )
        self.assertEqual(result, [0])

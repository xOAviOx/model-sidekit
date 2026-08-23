import unittest

from tools import inference


class TestInference(unittest.TestCase):
    def test_prompt(self):
        result = inference.prompt(
            {"input": 1000, "output": 500, "in_rate": 1, "out_rate": 4, "calls": 10}
        )
        self.assertAlmostEqual(result, 0.001)

    def test_completion(self):
        result = inference.completion(
            {"input": 1000, "output": 500, "in_rate": 1, "out_rate": 4, "calls": 10}
        )
        self.assertAlmostEqual(result, 0.002)

    def test_batch(self):
        result = inference.batch(
            {"input": 1000, "output": 500, "in_rate": 1, "out_rate": 4, "calls": 10}
        )
        self.assertAlmostEqual(result, 0.03)

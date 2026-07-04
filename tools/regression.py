"""Score numeric truth and prediction pairs."""

import statistics


def mae(pairs):
    """Average absolute errors."""
    return statistics.mean(abs(a - b) for a, b in pairs)

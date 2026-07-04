"""Score numeric truth and prediction pairs."""

import math
import statistics


def mae(pairs):
    """Average absolute errors."""
    return statistics.mean(abs(a - b) for a, b in pairs)


def rmse(pairs):
    """Compute root mean squared error."""
    return math.sqrt(statistics.mean((a - b) ** 2 for a, b in pairs))


def bias(pairs):
    """Estimate signed prediction drift."""
    return statistics.mean(b - a for a, b in pairs)

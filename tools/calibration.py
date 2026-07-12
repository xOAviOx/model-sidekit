"""Audit binary label and probability pairs."""

import math
import statistics


def brier(pairs):
    """Measure mean squared probability error."""
    if not (all(y in (0, 1) and 0 <= p <= 1 for y, p in pairs)):
        raise ValueError("Expected all(y in (0,1) and 0<=p<=1 for y,p in pairs)")
    return statistics.mean((p - y) ** 2 for y, p in pairs)


def loss(pairs):
    """Compute binary log loss clipped at 1e-15."""
    brier(pairs)
    return -statistics.mean(math.log(max(1e-15, p if y else 1 - p)) for y, p in pairs)


def gap(pairs):
    """Compare average forecast with observed rate."""
    brier(pairs)
    return statistics.mean(p - y for y, p in pairs)

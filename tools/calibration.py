"""Audit binary label and probability pairs."""

import statistics


def brier(pairs):
    """Measure mean squared probability error."""
    if not (all(y in (0, 1) and 0 <= p <= 1 for y, p in pairs)):
        raise ValueError("Expected all(y in (0,1) and 0<=p<=1 for y,p in pairs)")
    return statistics.mean((p - y) ** 2 for y, p in pairs)

"""Prepare numeric features."""

import statistics


def minmax(values):
    """Scale to unit range with zeros for constants."""
    lo = min(values)
    span = max(values) - lo
    return [(x - lo) / (span or 1) for x in values]


def standard(values):
    """Standardize by population deviation with zeros for constants."""
    m = statistics.mean(values)
    s = statistics.pstdev(values)
    return [(x - m) / (s or 1) for x in values]


def center(values):
    """Subtract the median."""
    m = statistics.median(values)
    return [x - m for x in values]

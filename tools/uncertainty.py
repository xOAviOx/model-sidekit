"""Measure uncertainty from nonnegative weights."""

import math


def entropy(weights):
    """Compute Shannon entropy in bits."""
    s = sum(weights)
    if not (s > 0 and min(weights) >= 0):
        raise ValueError("Expected s>0 and min(weights)>=0")
    return -sum(x / s * math.log2(x / s) for x in weights if x)


def perplexity(weights):
    """Estimate the effective number of options."""
    return 2 ** entropy(weights)


def gini(weights):
    """Measure Gini impurity."""
    s = sum(weights)
    if not (s > 0 and min(weights) >= 0):
        raise ValueError("Expected s>0 and min(weights)>=0")
    return 1 - sum((x / s) ** 2 for x in weights)

"""Evaluate ordered relevance grades."""

import math


def reciprocal(grades):
    """Find reciprocal rank of the first positive result."""
    return next((1 / i for i, g in enumerate(grades, 1) if g > 0), 0)


def dcg(grades):
    """Discount exponential gains by position."""
    return sum((2**g - 1) / math.log2(i + 2) for i, g in enumerate(grades))


def ndcg(grades):
    """Normalize gain against ideal ordering."""
    return dcg(grades) / (dcg(sorted(grades, reverse=True)) or 1)

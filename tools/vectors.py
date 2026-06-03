"""Compare embedding vectors."""

import math


def dot(pair):
    """Compute the inner product."""
    return sum(a * b for a, b in zip(*pair, strict=True))


def distance(pair):
    """Measure Euclidean distance."""
    return math.dist(*pair)

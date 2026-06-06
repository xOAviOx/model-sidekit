"""Compare embedding vectors."""

import math


def dot(pair):
    """Compute the inner product."""
    return sum(a * b for a, b in zip(*pair, strict=True))


def distance(pair):
    """Measure Euclidean distance."""
    return math.dist(*pair)


def cosine(pair):
    """Compare directions of nonzero vectors."""
    return dot(pair) / (math.hypot(*pair[0]) * math.hypot(*pair[1]))


def unit(vector):
    """Scale a vector to unit length."""
    return [x / math.hypot(*vector) for x in vector]


def l1(vector):
    """Measure total absolute magnitude."""
    return sum(map(abs, vector))


def peak(vector):
    """Locate the largest absolute component."""
    return max(range(len(vector)), key=lambda i: abs(vector[i]))

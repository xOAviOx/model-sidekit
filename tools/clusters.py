"""Summarize a cluster of points."""

import math
import statistics


def center(points):
    """Average each dimension."""
    return [statistics.mean(c) for c in zip(*points, strict=True)]


def radius(points):
    """Find the farthest distance from the centroid."""
    c = center(points)
    return max(math.dist(p, c) for p in points)


def inertia(points):
    """Sum squared distances to the centroid."""
    c = center(points)
    return sum(sum((a - b) ** 2 for a, b in zip(p, c, strict=True)) for p in points)

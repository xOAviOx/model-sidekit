"""Summarize a cluster of points."""

import statistics


def center(points):
    """Average each dimension."""
    return [statistics.mean(c) for c in zip(*points, strict=True)]

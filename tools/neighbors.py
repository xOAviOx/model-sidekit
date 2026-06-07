"""Search a small embedding index."""

import math


def distances(data):
    """Score each row against the query."""
    return [math.dist(data["query"], v) for v in data["items"]]


def order(data):
    """Rank row indices nearest first."""
    scores = distances(data)
    return sorted(range(len(scores)), key=scores.__getitem__)


def nearest(data):
    """Retrieve the closest vector."""
    return data["items"][order(data)[0]]

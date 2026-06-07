"""Search a small embedding index."""

import math


def distances(data):
    """Score each row against the query."""
    return [math.dist(data["query"], v) for v in data["items"]]

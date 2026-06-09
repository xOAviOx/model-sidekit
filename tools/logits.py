"""Inspect a classifier output."""

import math


def softmax(scores):
    """Convert logits into probabilities without exponential overflow."""
    m = max(scores)
    w = [math.exp(x - m) for x in scores]
    s = sum(w)
    return [v / s for v in w]


def winner(scores):
    """Return the first maximum class index."""
    return max(range(len(scores)), key=scores.__getitem__)

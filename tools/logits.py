"""Inspect a classifier output."""

import math


def softmax(scores):
    """Convert logits into probabilities without exponential overflow."""
    m = max(scores)
    w = [math.exp(x - m) for x in scores]
    s = sum(w)
    return [v / s for v in w]

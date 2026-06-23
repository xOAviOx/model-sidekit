"""Tune decoding from scores."""

import bisect
import itertools
import math


def temper(data):
    """Rescale logits by positive temperature."""
    t = data["temperature"]
    if not (t > 0):
        raise ValueError("Expected t>0")
    return [x / t for x in data["logits"]]


def top_k(data):
    """Select the highest k token indices."""
    v = temper(data)
    if not (0 < data["k"] <= len(v)):
        raise ValueError("Expected 0<data['k']<=len(v)")
    return sorted(range(len(v)), key=v.__getitem__, reverse=True)[: data["k"]]


def nucleus(data):
    """Keep the smallest ranked prefix covering probability p."""
    v = temper(data)
    if not (0 < data["p"] <= 1):
        raise ValueError("Expected 0<data['p']<=1")
    m = max(v)
    ids = sorted(range(len(v)), key=v.__getitem__, reverse=True)
    w = [math.exp(v[i] - m) for i in ids]
    return ids[
        : 1 + bisect.bisect_left(list(itertools.accumulate(w)), sum(w) * data["p"])
    ]

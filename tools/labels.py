"""Inspect class balance."""

import collections


def counts(labels):
    """Count examples by label."""
    return dict(collections.Counter(labels))


def weights(labels):
    """Compute inverse frequency class weights."""
    c = counts(labels)
    return {k: len(labels) / (len(c) * n) for k, n in c.items()}


def baseline(labels):
    """Estimate majority classifier accuracy."""
    return max(counts(labels).values()) / len(labels)

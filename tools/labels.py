"""Inspect class balance."""

import collections


def counts(labels):
    """Count examples by label."""
    return dict(collections.Counter(labels))

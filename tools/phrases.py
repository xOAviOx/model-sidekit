"""Extract adjacent word features."""

import collections
import itertools
import re


def tokens(text):
    """Split Unicode words ignoring case."""
    return re.findall(r"\w+", text.casefold())


def bigrams(text):
    """Count adjacent word pairs."""
    t = tokens(text)
    return dict(collections.Counter(" ".join(p) for p in itertools.pairwise(t)))


def trigrams(text):
    """Generate sliding three word phrases."""
    t = tokens(text)
    return [" ".join(p) for p in zip(t, t[1:], t[2:])]

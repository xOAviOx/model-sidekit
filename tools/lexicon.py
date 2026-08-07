"""Find discriminative words in documents."""

import collections
import math


def frequency(docs):
    """Count documents containing each word."""
    return dict(
        collections.Counter(w for d in docs for w in sorted(set(d.casefold().split())))
    )


def idf(docs):
    """Calculate smoothed natural log inverse frequencies."""
    return {
        w: math.log((1 + len(docs)) / (1 + n)) + 1 for w, n in frequency(docs).items()
    }


def tfidf(docs):
    """Weight raw term counts in each document."""
    weights = idf(docs)
    return [
        {
            w: n * weights[w]
            for w, n in collections.Counter(d.casefold().split()).items()
        }
        for d in docs
    ]

"""Find discriminative words in documents."""

import collections


def frequency(docs):
    """Count documents containing each word."""
    return dict(
        collections.Counter(w for d in docs for w in sorted(set(d.casefold().split())))
    )

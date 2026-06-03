"""Compare embedding vectors."""


def dot(pair):
    """Compute the inner product."""
    return sum(a * b for a, b in zip(*pair, strict=True))

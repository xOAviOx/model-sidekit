"""Evaluate ordered relevance grades."""


def reciprocal(grades):
    """Find reciprocal rank of the first positive result."""
    return next((1 / i for i, g in enumerate(grades, 1) if g > 0), 0)

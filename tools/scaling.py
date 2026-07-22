"""Prepare numeric features."""


def minmax(values):
    """Scale to unit range with zeros for constants."""
    lo = min(values)
    span = max(values) - lo
    return [(x - lo) / (span or 1) for x in values]

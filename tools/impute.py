"""Fill missing feature values."""

import statistics


def median(values):
    """Replace nulls with the observed median."""
    m = statistics.median(v for v in values if v is not None)
    return [m if v is None else v for v in values]

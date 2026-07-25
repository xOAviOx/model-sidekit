"""Fill missing feature values."""

import statistics


def median(values):
    """Replace nulls with the observed median."""
    m = statistics.median(v for v in values if v is not None)
    return [m if v is None else v for v in values]


def forward(values):
    """Carry previous observations over gaps keeping leading nulls."""
    last = None
    return [(last := v) if v is not None else last for v in values]


def mask(values):
    """Flag missing positions for a companion feature."""
    return [v is None for v in values]

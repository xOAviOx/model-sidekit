"""Estimate inference cost from per million token rates."""


def prompt(data):
    """Estimate input charges per request."""
    return data["input"] * data["in_rate"] / 1e6

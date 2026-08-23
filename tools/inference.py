"""Estimate inference cost from per million token rates."""


def prompt(data):
    """Estimate input charges per request."""
    return data["input"] * data["in_rate"] / 1e6


def completion(data):
    """Estimate output charges per request."""
    return data["output"] * data["out_rate"] / 1e6


def batch(data):
    """Project total charges across similar requests."""
    return (prompt(data) + completion(data)) * data["calls"]

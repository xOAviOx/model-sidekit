"""Audit simple named prompt placeholders."""

import re


def slots(data):
    """Extract unique brace identifiers in first use order."""
    return list(dict.fromkeys(re.findall(r"{([A-Za-z_]\w*)}", data["prompt"])))


def missing(data):
    """List slots without a provided value."""
    return [k for k in slots(data) if k not in data["values"]]


def unused(data):
    """Find values absent from the template."""
    return sorted(data["values"].keys() - set(slots(data)))

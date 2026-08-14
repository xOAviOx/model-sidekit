"""Audit simple named prompt placeholders."""

import re


def slots(data):
    """Extract unique brace identifiers in first use order."""
    return list(dict.fromkeys(re.findall(r"{([A-Za-z_]\w*)}", data["prompt"])))

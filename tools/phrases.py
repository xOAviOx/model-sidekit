"""Extract adjacent word features."""

import re


def tokens(text):
    """Split Unicode words ignoring case."""
    return re.findall(r"\w+", text.casefold())

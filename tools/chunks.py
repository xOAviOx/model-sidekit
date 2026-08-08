"""Prepare overlapping word windows for retrieval."""


def spans(data):
    """Find half open word offsets without redundant trailing chunks."""
    n = len(data["text"].split())
    s, o = data["size"], data["overlap"]
    if not (0 <= o < s):
        raise ValueError("Expected 0<=o<s")
    return [[i, min(n, i + s)] for i in range(0, max(1, n - o), s - o)] if n else []


def split(data):
    """Extract normalized passages."""
    words = data["text"].split()
    return [" ".join(words[a:b]) for a, b in spans(data)]


def overhead(data):
    """Count extra words processed due to overlap."""
    return sum(b - a for a, b in spans(data)) - len(data["text"].split())

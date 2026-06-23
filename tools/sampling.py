"""Tune decoding from scores."""


def temper(data):
    """Rescale logits by positive temperature."""
    t = data["temperature"]
    if not (t > 0):
        raise ValueError("Expected t>0")
    return [x / t for x in data["logits"]]

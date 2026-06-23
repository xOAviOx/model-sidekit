"""Tune decoding from scores."""


def temper(data):
    """Rescale logits by positive temperature."""
    t = data["temperature"]
    if not (t > 0):
        raise ValueError("Expected t>0")
    return [x / t for x in data["logits"]]


def top_k(data):
    """Select the highest k token indices."""
    v = temper(data)
    if not (0 < data["k"] <= len(v)):
        raise ValueError("Expected 0<data['k']<=len(v)")
    return sorted(range(len(v)), key=v.__getitem__, reverse=True)[: data["k"]]

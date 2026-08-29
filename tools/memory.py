"""Estimate dense model storage excluding overhead."""


def packed(data):
    """Compute bytes with final byte padding."""
    if not (data["params"] >= 0 and data["bits"] > 0):
        raise ValueError("Expected data['params']>=0 and data['bits']>0")
    return (data["params"] * data["bits"] + 7) // 8


def gib(data):
    """Convert a single packed copy to GiB."""
    return packed(data) / 2**30


def replicas(data):
    """Project GiB across replicated weights."""
    return gib(data) * data["copies"]

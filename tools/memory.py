"""Estimate dense model storage excluding overhead."""


def packed(data):
    """Compute bytes with final byte padding."""
    if not (data["params"] >= 0 and data["bits"] > 0):
        raise ValueError("Expected data['params']>=0 and data['bits']>0")
    return (data["params"] * data["bits"] + 7) // 8

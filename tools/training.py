"""Plan batches for a single worker."""

import math


def batches(data):
    """Count batches including the partial final one."""
    if not (data["batch"] > 0 and data["rows"] >= 0):
        raise ValueError("Expected data['batch']>0 and data['rows']>=0")
    return math.ceil(data["rows"] / data["batch"])

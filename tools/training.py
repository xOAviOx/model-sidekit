"""Plan batches for a single worker."""

import math


def batches(data):
    """Count batches including the partial final one."""
    if not (data["batch"] > 0 and data["rows"] >= 0):
        raise ValueError("Expected data['batch']>0 and data['rows']>=0")
    return math.ceil(data["rows"] / data["batch"])


def steps(data):
    """Count updates flushing gradients each epoch."""
    if not (data["accumulate"] > 0):
        raise ValueError("Expected data['accumulate']>0")
    return math.ceil(batches(data) / data["accumulate"]) * data["epochs"]


def padding(data):
    """Count padding slots for fixed size batches per epoch."""
    return batches(data) * data["batch"] - data["rows"]

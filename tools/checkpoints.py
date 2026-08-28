"""Choose checkpoints by validation loss."""


def best(losses):
    """Locate the earliest minimum epoch starting at one."""
    return losses.index(min(losses)) + 1


def stale(losses):
    """Count epochs since the best result."""
    return len(losses) - best(losses)


def drift(losses):
    """Measure loss increase from the best epoch."""
    return losses[-1] - min(losses)

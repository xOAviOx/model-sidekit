"""Evaluate binary predictions as truth and guess pairs."""


def matrix(pairs):
    """Count examples by truth row and prediction column."""
    if not (all(a in (0, 1) and b in (0, 1) for a, b in pairs)):
        raise ValueError("Expected all(a in (0,1) and b in (0,1) for a,b in pairs)")
    return [
        [sum(a == i and b == j for a, b in pairs) for j in range(2)] for i in range(2)
    ]


def precision(pairs):
    """Score positive guesses with zero for no guesses."""
    (_, fp), (_, tp) = matrix(pairs)
    return tp / (tp + fp or 1)


def recall(pairs):
    """Score positive coverage with zero for no positives."""
    _, (fn, tp) = matrix(pairs)
    return tp / (tp + fn or 1)


def f1(pairs):
    """Combine precision and recall harmonically."""
    p, r = precision(pairs), recall(pairs)
    return 2 * p * r / (p + r or 1)


def specificity(pairs):
    """Measure negative recall with zero for no negatives."""
    (tn, fp), _ = matrix(pairs)
    return tn / (tn + fp or 1)


def accuracy(pairs):
    """Score exact matches."""
    (tn, _), (_, tp) = matrix(pairs)
    return (tn + tp) / len(pairs)

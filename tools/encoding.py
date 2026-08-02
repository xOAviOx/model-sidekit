"""Encode categorical features."""


def vocabulary(labels):
    """Assign stable indices by sorted label."""
    return {x: i for i, x in enumerate(sorted(set(labels)))}


def ordinal(labels):
    """Convert labels to integer IDs."""
    v = vocabulary(labels)
    return [v[x] for x in labels]


def one_hot(labels):
    """Expand IDs into binary indicator rows."""
    v = vocabulary(labels)
    return [[int(x == k) for k in v] for x in labels]

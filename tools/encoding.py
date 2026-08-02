"""Encode categorical features."""


def vocabulary(labels):
    """Assign stable indices by sorted label."""
    return {x: i for i, x in enumerate(sorted(set(labels)))}

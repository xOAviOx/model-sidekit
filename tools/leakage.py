"""Detect text overlap between dataset splits."""


def shared(splits):
    """Find case and whitespace normalized duplicates across splits."""
    a, b = ({" ".join(x.casefold().split()) for x in rows} for rows in splits)
    return sorted(a & b)

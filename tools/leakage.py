"""Detect text overlap between dataset splits."""


def shared(splits):
    """Find case and whitespace normalized duplicates across splits."""
    a, b = ({" ".join(x.casefold().split()) for x in rows} for rows in splits)
    return sorted(a & b)


def affected(splits):
    """Locate contaminated evaluation rows."""
    bad = set(shared(splits))
    return [i for i, x in enumerate(splits[1]) if " ".join(x.casefold().split()) in bad]


def clean(splits):
    """Filter overlapping rows out of evaluation."""
    bad = set(affected(splits))
    return [x for i, x in enumerate(splits[1]) if i not in bad]

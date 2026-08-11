"""Search short passages by word overlap."""


def scores(data):
    """Calculate casefolded Jaccard similarity."""
    q = set(data["query"].casefold().split())
    return [
        len(q & t) / (len(q.union(t)) or 1)
        for t in (set(x.casefold().split()) for x in data["docs"])
    ]


def rank(data):
    """Sort matching passage IDs by score."""
    s = scores(data)
    return sorted((i for i, v in enumerate(s) if v), key=s.__getitem__, reverse=True)


def best(data):
    """Return the strongest passage or null for no overlap."""
    ids = rank(data)
    return data["docs"][ids[0]] if ids else None

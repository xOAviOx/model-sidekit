"""Search short passages by word overlap."""


def scores(data):
    """Calculate casefolded Jaccard similarity."""
    q = set(data["query"].casefold().split())
    return [
        len(q & t) / (len(q.union(t)) or 1)
        for t in (set(x.casefold().split()) for x in data["docs"])
    ]

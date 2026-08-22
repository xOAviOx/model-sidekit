"""Plan token budgets with measured counts."""

import bisect
import itertools


def capacity(data):
    """Reserve space for system and output tokens."""
    if not (
        min([data["limit"], data["system"], data["output"], *data["messages"]]) >= 0
    ):
        raise ValueError(
            "Expected min([data['limit'],data['system'],data['output'],*data['messages']])>=0"
        )
    return data["limit"] - data["system"] - data["output"]


def overflow(data):
    """Count excess tokens in the request."""
    return max(0, sum(data["messages"]) - capacity(data))


def retain(data):
    """Return the longest suffix of whole messages that fits."""
    budget = capacity(data)
    if not (budget >= 0):
        raise ValueError("Expected budget>=0")
    n = bisect.bisect_right(
        list(itertools.accumulate(reversed(data["messages"]))), budget
    )
    return data["messages"][-n:] if n else []

"""Plan token budgets with measured counts."""


def capacity(data):
    """Reserve space for system and output tokens."""
    if not (
        min([data["limit"], data["system"], data["output"], *data["messages"]]) >= 0
    ):
        raise ValueError(
            "Expected min([data['limit'],data['system'],data['output'],*data['messages']])>=0"
        )
    return data["limit"] - data["system"] - data["output"]

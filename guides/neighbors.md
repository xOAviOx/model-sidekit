# Search a small embedding index

[All projects](../README.md) · [Source](../tools/neighbors.py) · [Tests](../tests/test_neighbors.py)

## `distances`

Score each row against the query.

```sh
python3 run.py neighbors distances '{"query":[1],"items":[[2],[4]]}'
```

```json
[1.0, 3.0]
```

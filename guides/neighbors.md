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

## `order`

Rank row indices nearest first.

```sh
python3 run.py neighbors order '{"query":[1],"items":[[2],[4]]}'
```

```json
[0, 1]
```

## `nearest`

Retrieve the closest vector.

```sh
python3 run.py neighbors nearest '{"query":[1],"items":[[2],[4]]}'
```

```json
[2]
```

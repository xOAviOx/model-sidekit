# Prepare overlapping word windows for retrieval

[All projects](../README.md) · [Source](../tools/chunks.py) · [Tests](../tests/test_chunks.py)

## `spans`

Find half open word offsets without redundant trailing chunks.

```sh
python3 run.py chunks spans '{"text":"a b c d e f","size":3,"overlap":1}'
```

```json
[[0, 3], [2, 5], [4, 6]]
```

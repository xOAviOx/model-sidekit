# Search short passages by word overlap

[All projects](../README.md) · [Source](../tools/retrieval.py) · [Tests](../tests/test_retrieval.py)

## `scores`

Calculate casefolded Jaccard similarity.

```sh
python3 run.py retrieval scores '{"query":"blue sky","docs":["green","sky"]}'
```

```json
[0.0, 0.5]
```

## `rank`

Sort matching passage IDs by score.

```sh
python3 run.py retrieval rank '{"query":"blue sky","docs":["green","sky"]}'
```

```json
[1]
```

## `best`

Return the strongest passage or null for no overlap.

```sh
python3 run.py retrieval best '{"query":"blue sky","docs":["green","sky"]}'
```

```json
"sky"
```

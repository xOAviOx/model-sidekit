# Choose checkpoints by validation loss

[All projects](../README.md) · [Source](../tools/checkpoints.py) · [Tests](../tests/test_checkpoints.py)

## `best`

Locate the earliest minimum epoch starting at one.

```sh
python3 run.py checkpoints best '[3,2,1,1.2,1.4]'
```

```json
3
```

## `stale`

Count epochs since the best result.

```sh
python3 run.py checkpoints stale '[3,2,1,1.2,1.4]'
```

```json
2
```

## `drift`

Measure loss increase from the best epoch.

```sh
python3 run.py checkpoints drift '[3,2,1,1.2,1.4]'
```

```json
0.3999999999999999
```

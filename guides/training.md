# Plan batches for a single worker

[All projects](../README.md) · [Source](../tools/training.py) · [Tests](../tests/test_training.py)

## `batches`

Count batches including the partial final one.

```sh
python3 run.py training batches '{"rows":10001,"batch":16,"accumulate":4,"epochs":3}'
```

```json
626
```

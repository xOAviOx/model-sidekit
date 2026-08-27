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

## `steps`

Count updates flushing gradients each epoch.

```sh
python3 run.py training steps '{"rows":10001,"batch":16,"accumulate":4,"epochs":3}'
```

```json
471
```

## `padding`

Count padding slots for fixed size batches per epoch.

```sh
python3 run.py training padding '{"rows":10001,"batch":16,"accumulate":4,"epochs":3}'
```

```json
15
```

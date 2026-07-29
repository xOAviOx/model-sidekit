# Inspect class balance

[All projects](../README.md) · [Source](../tools/labels.py) · [Tests](../tests/test_labels.py)

## `counts`

Count examples by label.

```sh
python3 run.py labels counts '["dog","cat","dog"]'
```

```json
{"dog": 2, "cat": 1}
```

## `weights`

Compute inverse frequency class weights.

```sh
python3 run.py labels weights '["dog","cat","dog"]'
```

```json
{"dog": 0.75, "cat": 1.5}
```

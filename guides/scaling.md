# Prepare numeric features

[All projects](../README.md) · [Source](../tools/scaling.py) · [Tests](../tests/test_scaling.py)

## `minmax`

Scale to unit range with zeros for constants.

```sh
python3 run.py scaling minmax '[10,25,30]'
```

```json
[0.0, 0.75, 1.0]
```

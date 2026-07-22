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

## `standard`

Standardize by population deviation with zeros for constants.

```sh
python3 run.py scaling standard '[10,25,30]'
```

```json
[-1.3728129459672882, 0.3922322702763679, 0.98058067569092]
```

## `center`

Subtract the median.

```sh
python3 run.py scaling center '[10,25,30]'
```

```json
[-15, 0, 5]
```

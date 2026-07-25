# Fill missing feature values

[All projects](../README.md) · [Source](../tools/impute.py) · [Tests](../tests/test_impute.py)

## `median`

Replace nulls with the observed median.

```sh
python3 run.py impute median '[4,null,9,2]'
```

```json
[4, 4, 9, 2]
```

## `forward`

Carry previous observations over gaps keeping leading nulls.

```sh
python3 run.py impute forward '[4,null,9,2]'
```

```json
[4, 4, 9, 2]
```

## `mask`

Flag missing positions for a companion feature.

```sh
python3 run.py impute mask '[4,null,9,2]'
```

```json
[false, true, false, false]
```

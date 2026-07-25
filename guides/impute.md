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

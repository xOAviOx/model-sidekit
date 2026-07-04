# Score numeric truth and prediction pairs

[All projects](../README.md) · [Source](../tools/regression.py) · [Tests](../tests/test_regression.py)

## `mae`

Average absolute errors.

```sh
python3 run.py regression mae '[[3,4],[5,3]]'
```

```json
1.5
```

## `rmse`

Compute root mean squared error.

```sh
python3 run.py regression rmse '[[3,4],[5,3]]'
```

```json
1.5811388300841898
```

## `bias`

Estimate signed prediction drift.

```sh
python3 run.py regression bias '[[3,4],[5,3]]'
```

```json
-0.5
```

# Audit binary label and probability pairs

[All projects](../README.md) · [Source](../tools/calibration.py) · [Tests](../tests/test_calibration.py)

## `brier`

Measure mean squared probability error.

```sh
python3 run.py calibration brier '[[1,0.9],[1,0.6],[0,0.4]]'
```

```json
0.11000000000000001
```

## `loss`

Compute binary log loss clipped at 1e-15.

```sh
python3 run.py calibration loss '[[1,0.9],[1,0.6],[0,0.4]]'
```

```json
0.3756705877299359
```

## `gap`

Compare average forecast with observed rate.

```sh
python3 run.py calibration gap '[[1,0.9],[1,0.6],[0,0.4]]'
```

```json
-0.033333333333333326
```

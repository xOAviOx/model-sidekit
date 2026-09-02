# Backtest simple time series baselines

[All projects](../README.md) · [Source](../tools/forecast.py) · [Tests](../tests/test_forecast.py)

## `naive`

Predict the next observation by persistence.

```sh
python3 run.py forecast naive '[3,5,4,7,6]'
```

```json
6
```

## `trend`

Extrapolate average change per period.

```sh
python3 run.py forecast trend '[3,5,4,7,6]'
```

```json
6.75
```

## `error`

Measure historical one step persistence MAE.

```sh
python3 run.py forecast error '[3,5,4,7,6]'
```

```json
1.75
```

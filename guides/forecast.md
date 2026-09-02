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

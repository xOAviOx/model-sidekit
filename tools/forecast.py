"""Backtest simple time series baselines."""


def naive(series):
    """Predict the next observation by persistence."""
    return series[-1]

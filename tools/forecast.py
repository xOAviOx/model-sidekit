"""Backtest simple time series baselines."""


def naive(series):
    """Predict the next observation by persistence."""
    return series[-1]


def trend(series):
    """Extrapolate average change per period."""
    return series[-1] + (series[-1] - series[0]) / (len(series) - 1)

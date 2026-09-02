"""Backtest simple time series baselines."""

import itertools
import statistics


def naive(series):
    """Predict the next observation by persistence."""
    return series[-1]


def trend(series):
    """Extrapolate average change per period."""
    return series[-1] + (series[-1] - series[0]) / (len(series) - 1)


def error(series):
    """Measure historical one step persistence MAE."""
    return statistics.mean(abs(a - b) for a, b in itertools.pairwise(series))

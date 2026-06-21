# Measure uncertainty from nonnegative weights

[All projects](../README.md) · [Source](../tools/uncertainty.py) · [Tests](../tests/test_uncertainty.py)

## `entropy`

Compute Shannon entropy in bits.

```sh
python3 run.py uncertainty entropy '[1,3,6]'
```

```json
1.295461844238322
```

## `perplexity`

Estimate the effective number of options.

```sh
python3 run.py uncertainty perplexity '[1,3,6]'
```

```json
2.454555595891148
```

## `gini`

Measure Gini impurity.

```sh
python3 run.py uncertainty gini '[1,3,6]'
```

```json
0.54
```

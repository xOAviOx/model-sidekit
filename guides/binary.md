# Evaluate binary predictions as truth and guess pairs

[All projects](../README.md) · [Source](../tools/binary.py) · [Tests](../tests/test_binary.py)

## `matrix`

Count examples by truth row and prediction column.

```sh
python3 run.py binary matrix '[[1,1],[0,0],[1,0]]'
```

```json
[[1, 0], [1, 1]]
```

## `precision`

Score positive guesses with zero for no guesses.

```sh
python3 run.py binary precision '[[1,1],[0,0],[1,0]]'
```

```json
1.0
```

## `recall`

Score positive coverage with zero for no positives.

```sh
python3 run.py binary recall '[[1,1],[0,0],[1,0]]'
```

```json
0.5
```

## `f1`

Combine precision and recall harmonically.

```sh
python3 run.py binary f1 '[[0,1],[1,1],[1,1]]'
```

```json
0.8
```

## `specificity`

Measure negative recall with zero for no negatives.

```sh
python3 run.py binary specificity '[[0,1],[1,1],[1,1]]'
```

```json
0.0
```

## `accuracy`

Score exact matches.

```sh
python3 run.py binary accuracy '[[0,1],[1,1],[1,1]]'
```

```json
0.6666666666666666
```

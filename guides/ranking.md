# Evaluate ordered relevance grades

[All projects](../README.md) · [Source](../tools/ranking.py) · [Tests](../tests/test_ranking.py)

## `reciprocal`

Find reciprocal rank of the first positive result.

```sh
python3 run.py ranking reciprocal '[0,3,1,0]'
```

```json
0.5
```

## `dcg`

Discount exponential gains by position.

```sh
python3 run.py ranking dcg '[0,3,1,0]'
```

```json
4.9165082750002025
```

## `ndcg`

Normalize gain against ideal ordering.

```sh
python3 run.py ranking ndcg '[0,3,1,0]'
```

```json
0.6442869262030828
```

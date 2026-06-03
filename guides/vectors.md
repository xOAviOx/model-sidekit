# Compare embedding vectors

[All projects](../README.md) · [Source](../tools/vectors.py) · [Tests](../tests/test_vectors.py)

## `dot`

Compute the inner product.

```sh
python3 run.py vectors dot '[[1,0],[0,1]]'
```

```json
0
```

## `distance`

Measure Euclidean distance.

```sh
python3 run.py vectors distance '[[1,0],[0,1]]'
```

```json
1.4142135623730951
```

## `cosine`

Compare directions of nonzero vectors.

```sh
python3 run.py vectors cosine '[[1,0],[0,1]]'
```

```json
0.0
```

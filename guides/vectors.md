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

## `unit`

Scale a vector to unit length.

```sh
python3 run.py vectors unit '[6,8]'
```

```json
[0.6, 0.8]
```

## `l1`

Measure total absolute magnitude.

```sh
python3 run.py vectors l1 '[6,8]'
```

```json
14
```

## `peak`

Locate the largest absolute component.

```sh
python3 run.py vectors peak '[6,8]'
```

```json
1
```

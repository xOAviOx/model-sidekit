# Summarize a cluster of points

[All projects](../README.md) · [Source](../tools/clusters.py) · [Tests](../tests/test_clusters.py)

## `center`

Average each dimension.

```sh
python3 run.py clusters center '[[1],[3],[8]]'
```

```json
[4]
```

## `radius`

Find the farthest distance from the centroid.

```sh
python3 run.py clusters radius '[[1],[3],[8]]'
```

```json
4.0
```

## `inertia`

Sum squared distances to the centroid.

```sh
python3 run.py clusters inertia '[[1],[3],[8]]'
```

```json
26
```

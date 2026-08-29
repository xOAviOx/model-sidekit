# Estimate dense model storage excluding overhead

[All projects](../README.md) · [Source](../tools/memory.py) · [Tests](../tests/test_memory.py)

## `packed`

Compute bytes with final byte padding.

```sh
python3 run.py memory packed '{"params":7000000000,"bits":4,"copies":2}'
```

```json
3500000000
```

## `gib`

Convert a single packed copy to GiB.

```sh
python3 run.py memory gib '{"params":7000000000,"bits":4,"copies":2}'
```

```json
3.259629011154175
```

## `replicas`

Project GiB across replicated weights.

```sh
python3 run.py memory replicas '{"params":7000000000,"bits":4,"copies":2}'
```

```json
6.51925802230835
```

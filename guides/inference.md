# Estimate inference cost from per million token rates

[All projects](../README.md) · [Source](../tools/inference.py) · [Tests](../tests/test_inference.py)

## `prompt`

Estimate input charges per request.

```sh
python3 run.py inference prompt '{"input":25000,"output":5000,"in_rate":2,"out_rate":8,"calls":100}'
```

```json
0.05
```

## `completion`

Estimate output charges per request.

```sh
python3 run.py inference completion '{"input":25000,"output":5000,"in_rate":2,"out_rate":8,"calls":100}'
```

```json
0.04
```

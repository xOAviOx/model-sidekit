# Tune decoding from scores

[All projects](../README.md) · [Source](../tools/sampling.py) · [Tests](../tests/test_sampling.py)

## `temper`

Rescale logits by positive temperature.

```sh
python3 run.py sampling temper '{"logits":[2,3,1],"temperature":0.5,"k":2,"p":0.8}'
```

```json
[4.0, 6.0, 2.0]
```

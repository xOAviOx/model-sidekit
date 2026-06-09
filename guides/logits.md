# Inspect a classifier output

[All projects](../README.md) · [Source](../tools/logits.py) · [Tests](../tests/test_logits.py)

## `softmax`

Convert logits into probabilities without exponential overflow.

```sh
python3 run.py logits softmax '[1,3,2]'
```

```json
[0.09003057317038046, 0.6652409557748218, 0.24472847105479764]
```

## `winner`

Return the first maximum class index.

```sh
python3 run.py logits winner '[1,3,2]'
```

```json
1
```

## `margin`

Measure the top two logit gap.

```sh
python3 run.py logits margin '[1,3,2]'
```

```json
1
```

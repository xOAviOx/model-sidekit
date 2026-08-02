# Encode categorical features

[All projects](../README.md) · [Source](../tools/encoding.py) · [Tests](../tests/test_encoding.py)

## `vocabulary`

Assign stable indices by sorted label.

```sh
python3 run.py encoding vocabulary '["uk","in","ca"]'
```

```json
{"ca": 0, "in": 1, "uk": 2}
```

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

## `ordinal`

Convert labels to integer IDs.

```sh
python3 run.py encoding ordinal '["uk","in","ca"]'
```

```json
[2, 1, 0]
```

## `one_hot`

Expand IDs into binary indicator rows.

```sh
python3 run.py encoding one_hot '["uk","in","ca"]'
```

```json
[[0, 0, 1], [0, 1, 0], [1, 0, 0]]
```

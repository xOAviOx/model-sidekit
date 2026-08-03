# Detect text overlap between dataset splits

[All projects](../README.md) · [Source](../tools/leakage.py) · [Tests](../tests/test_leakage.py)

## `shared`

Find case and whitespace normalized duplicates across splits.

```sh
python3 run.py leakage shared '[["One","two"],["one","Three"]]'
```

```json
["one"]
```

## `affected`

Locate contaminated evaluation rows.

```sh
python3 run.py leakage affected '[["One","two"],["one","Three"]]'
```

```json
[0]
```

## `clean`

Filter overlapping rows out of evaluation.

```sh
python3 run.py leakage clean '[["One","two"],["one","Three"]]'
```

```json
["Three"]
```

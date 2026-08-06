# Extract adjacent word features

[All projects](../README.md) · [Source](../tools/phrases.py) · [Tests](../tests/test_phrases.py)

## `tokens`

Split Unicode words ignoring case.

```sh
python3 run.py phrases tokens '"New York, New York!"'
```

```json
["new", "york", "new", "york"]
```

## `bigrams`

Count adjacent word pairs.

```sh
python3 run.py phrases bigrams '"New York, New York!"'
```

```json
{"new york": 2, "york new": 1}
```

## `trigrams`

Generate sliding three word phrases.

```sh
python3 run.py phrases trigrams '"New York, New York!"'
```

```json
["new york new", "york new york"]
```

# Find discriminative words in documents

[All projects](../README.md) · [Source](../tools/lexicon.py) · [Tests](../tests/test_lexicon.py)

## `frequency`

Count documents containing each word.

```sh
python3 run.py lexicon frequency '["cat runs","dog runs"]'
```

```json
{"cat": 1, "runs": 2, "dog": 1}
```

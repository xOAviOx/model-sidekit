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

## `idf`

Calculate smoothed natural log inverse frequencies.

```sh
python3 run.py lexicon idf '["cat runs","dog runs"]'
```

```json
{"cat": 1.4054651081081644, "runs": 1.0, "dog": 1.4054651081081644}
```

## `tfidf`

Weight raw term counts in each document.

```sh
python3 run.py lexicon tfidf '["cat runs","dog runs"]'
```

```json
[{"cat": 1.4054651081081644, "runs": 1.0}, {"dog": 1.4054651081081644, "runs": 1.0}]
```

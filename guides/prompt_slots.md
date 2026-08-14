# Audit simple named prompt placeholders

[All projects](../README.md) · [Source](../tools/prompt_slots.py) · [Tests](../tests/test_prompt_slots.py)

## `slots`

Extract unique brace identifiers in first use order.

```sh
python3 run.py prompt_slots slots '{"prompt":"Hi {name}, {task}","values":{"name":"Ada"}}'
```

```json
["name", "task"]
```

## `missing`

List slots without a provided value.

```sh
python3 run.py prompt_slots missing '{"prompt":"Hi {name}, {task}","values":{"name":"Ada"}}'
```

```json
["task"]
```

## `unused`

Find values absent from the template.

```sh
python3 run.py prompt_slots unused '{"prompt":"Hi {name}, {task}","values":{"name":"Ada"}}'
```

```json
[]
```

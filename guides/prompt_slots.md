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

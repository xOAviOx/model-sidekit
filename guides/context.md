# Plan token budgets with measured counts

[All projects](../README.md) · [Source](../tools/context.py) · [Tests](../tests/test_context.py)

## `capacity`

Reserve space for system and output tokens.

```sh
python3 run.py context capacity '{"limit":8192,"system":300,"output":800,"messages":[800,1400,5000]}'
```

```json
7092
```

## `overflow`

Count excess tokens in the request.

```sh
python3 run.py context overflow '{"limit":8192,"system":300,"output":800,"messages":[800,1400,5000]}'
```

```json
108
```

## `retain`

Return the longest suffix of whole messages that fits.

```sh
python3 run.py context retain '{"limit":8192,"system":300,"output":800,"messages":[800,1400,5000]}'
```

```json
[1400, 5000]
```

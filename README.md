# Model Sidekit

Explore embeddings, evaluate predictions and plan inference with small JSON inputs.

## Try it

Use Python 3.11 or newer. No dependencies, network access or setup required.
Run `python3 run.py` to browse projects, then `python3 run.py PROJECT` for commands.
Pass one JSON value as the last argument or pipe JSON into standard input.
Each guide includes runnable examples. Array indices start at zero unless indicated.

```sh
python3 run.py vectors dot '[[1,0],[0,1]]'
```

Run all tests with `python3 -m unittest discover -s tests`.
These utilities are for small, well-formed inputs. Check the guides for units and conventions.

## Example library

Run `python3 examples.py` to browse projects and `python3 examples.py PROJECT`
to list named inputs and compatible commands. For example, try the following
from the repository root.

```sh
python3 examples.py vectors dot-parallel
python3 examples.py vectors dot-parallel --input-only | python3 run.py vectors dot
```

The [JSON fixtures](examples/) contain sample inputs and recorded outputs.
The test suite replays these snapshots to catch changes in behavior. They
supplement the independently specified unit tests.

## History

This collection was generated with Codex on December 17, 2026. Earlier Git author
dates are retrospective calendar assignments. The committer timestamps reflect
when the commits were created.

## Projects

| Project | Purpose |
| --- | --- |
| [vectors](guides/vectors.md) | Compare embedding vectors |
| [neighbors](guides/neighbors.md) | Search a small embedding index |
| [clusters](guides/clusters.md) | Summarize a cluster of points |
| [logits](guides/logits.md) | Inspect a classifier output |
| [uncertainty](guides/uncertainty.md) | Measure uncertainty from nonnegative weights |
| [sampling](guides/sampling.md) | Tune decoding from scores |
| [binary](guides/binary.md) | Evaluate binary predictions as truth and guess pairs |
| [regression](guides/regression.md) | Score numeric truth and prediction pairs |
| [ranking](guides/ranking.md) | Evaluate ordered relevance grades |
| [calibration](guides/calibration.md) | Audit binary label and probability pairs |
| [scaling](guides/scaling.md) | Prepare numeric features |
| [impute](guides/impute.md) | Fill missing feature values |
| [labels](guides/labels.md) | Inspect class balance |
| [encoding](guides/encoding.md) | Encode categorical features |
| [leakage](guides/leakage.md) | Detect text overlap between dataset splits |
| [phrases](guides/phrases.md) | Extract adjacent word features |
| [lexicon](guides/lexicon.md) | Find discriminative words in documents |
| [chunks](guides/chunks.md) | Prepare overlapping word windows for retrieval |
| [retrieval](guides/retrieval.md) | Search short passages by word overlap |
| [prompt_slots](guides/prompt_slots.md) | Audit simple named prompt placeholders |
| [context](guides/context.md) | Plan token budgets with measured counts |
| [inference](guides/inference.md) | Estimate inference cost from per million token rates |
| [training](guides/training.md) | Plan batches for a single worker |
| [checkpoints](guides/checkpoints.md) | Choose checkpoints by validation loss |
| [memory](guides/memory.md) | Estimate dense model storage excluding overhead |
| [forecast](guides/forecast.md) | Backtest simple time series baselines |

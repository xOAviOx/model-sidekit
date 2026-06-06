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

## Unicode normalization explorer

Use these offline probes to check whether preprocessing changes the text
or byte length sent to a tokenizer. Each entry includes the source character,
NFC, NFD and two UTF-8 byte lengths in source and NFD order. Byte lengths
and tokenizer token counts measure different things.

```sh
python3 reference.py 'é'
python3 reference.py U+00E9
python3 reference.py greek small tonos --limit 5
```

Search by code point, character, canonical equivalent or words in a Unicode
name. The corpus covers 1,064 characters with multi-code-point canonical
decompositions, excluding algorithmic Hangul syllables. It was generated with
[Python unicodedata](https://docs.python.org/3/library/unicodedata.html)
using Unicode 16.0.0. See [Unicode data terms](UNICODE-LICENSE).


The reference is an automated batch import. Each data commit adds one
indexed record to the JSON Lines collection. Author dates were deliberately
spread across earlier calendar dates for the profile graph. These dates
do not represent separate work sessions. The committer timestamps record
the actual import date.

### Reverse lookup by component

Run `python3 reference.py --mark U+0301` to find probes with a combining
acute accent. Supply a literal character or a U+ code point. The index
covers every character after the first in the decomposed sequence,
including components with a canonical combining class of zero.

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

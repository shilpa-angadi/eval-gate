# eval-gate

[![CI](https://github.com/shilpa-angadi/eval-gate/actions/workflows/ci.yml/badge.svg)](https://github.com/shilpa-angadi/eval-gate/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A tiny **eval gate**: fail CI when evaluation metrics regress past the thresholds you set. It is a
**GitHub Action**, a **CLI**, and a **dependency-free pip package** — the same gate pattern used across
my model repos, pulled out so any project can drop it in. No keys, no services, stdlib only.

## Demo

![evalgate passing a clean run, then failing when the thresholds tighten past the metrics](https://raw.githubusercontent.com/shilpa-angadi/eval-gate/demo-media/demo.gif)

```console
$ evalgate check --results examples/results.json --thresholds examples/thresholds.json
  [PASS] recall_at_10        0.49  (x >= 0.4)
  [PASS] ndcg_at_10        0.0497  (x >= 0.03)
  [PASS] faithfulness        0.62  (x >= 0.55)
  [PASS] p95_latency_ms       180  (x <= 250)
GATE PASSED (0 of 4 failing)
```

A metric named in the thresholds but **missing from the results fails the gate** — a dropped metric can
never silently pass.

## As a GitHub Action

```yaml
# .github/workflows/eval.yml
- uses: shilpa-angadi/eval-gate@v0.1.0
  with:
    results: eval/results.json        # your eval step writes this
    thresholds: eval/thresholds.json  # you commit this
```

The action installs the package from its own checkout (no PyPI needed) and runs the gate; a failure
fails the job. See [`examples/workflow.yml`](examples/workflow.yml).

## As a CLI / pip package

```bash
pip install eval-gate
evalgate check --results results.json --thresholds thresholds.json   # exit 1 if the gate fails
evalgate check --results results.json --thresholds thresholds.json --json
```

## Thresholds format

A JSON object mapping each metric to a rule. A rule is a **number** (treated as a minimum) or an object
with **`min`** and/or **`max`**:

```json
{
  "recall_at_10": { "min": 0.40 },
  "ndcg_at_10": 0.03,
  "p95_latency_ms": { "max": 250 }
}
```

Results is a flat JSON object of `metric -> number`. Only metrics listed in the thresholds are checked.

## Why

Every eval needs a line that says "ship or don't." Hard-coding that check in each repo drifts; this makes
it one declarative file plus one action step, so a prompt, model or data change gets measured before it
merges.

## License

MIT © 2026 Shilpa Angadi.

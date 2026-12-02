# Benchmark evidence for v0.1.0-alpha

## Inventory repair snapshot check — 2026-12-02

The available local `benchmark-002` materials contain a baseline Codex repair
and a pstack-assisted repair of the same inventory application. The harness
README describes seven public tests and six evaluator-only regression tests.
For this release review, both existing repaired snapshots were tested with the
same public tests and the same evaluator. No agent repair run was repeated.

| Check | Baseline Codex snapshot | pstack snapshot |
| --- | --- | --- |
| Shared public tests | 7/7 passed | 7/7 passed |
| Shared evaluator regressions | 6/6 passed | 6/6 passed |
| Repair wall time | Not recorded in available evidence | Not recorded in available evidence |
| Agent tokens / cost | Not recorded in available evidence | Not recorded in available evidence |

The evaluator covers decimal rounding, rejected-order atomicity, idempotent
cancellation, persistence with duplicate product names, negative quantities,
and duplicate-order retries. The observed result is a tie on these checks.
It does **not** establish superior quality, speed, or token efficiency over
baseline Codex. Test-run duration is not agent task duration.

The benchmark setup README still describes intentionally buggy starter copies;
the checked snapshots have since been repaired. Original prompts, model settings,
mode choices, agent traces, timing, and token accounting were not available with
the inspected benchmark materials. Evaluator isolation during the original runs
cannot be verified. There is one available repaired snapshot per condition,
with no repeated trials or statistical analysis. These checks do not cover all
possible inventory behavior or establish general performance.

## Reproduction and provenance

With the separate benchmark materials available, from `benchmark-002`:

```sh
(cd baseline && python3 -B -m unittest discover -s tests -p test_basic.py -v)
(cd pstack && python3 -B -m unittest discover -s tests -p test_basic.py -v)
python3 -B evaluator/run.py baseline
python3 -B evaluator/run.py pstack
```

The snapshot checks ran on Python 3.9.6; the benchmark's own documented
prerequisite is Python 3.10+. All four commands exited zero. No benchmark
application files were modified. Benchmark applications and the private answer
key are not included in this distribution; the commands require those separate
materials and are not part of the package test suite.

SHA-256 identifiers for the evaluated snapshots:

- Baseline inventory: `023d9a0e2442702a17bd891dc567a4673bc53eb7b2e9472da9d05be81fac925b`
- pstack inventory: `e23757ae2da6dee8955afd7fba17c9aa8cb292f356b7c4d0095b2fb906b6d483`
- Evaluator `tests/test_regressions.py`: `9953640767f9ec6d1e530fd5e4b4f537550c860064f2e699fe7ea2d813edd3c7`

Inventory identifiers hash the concatenation of each sorted `inventory/*.py`
filename, NUL, file bytes, and NUL. They identify outputs, not the original
agent sessions. Other local expense-tracker and task-server projects had no
shared scored report located during this review; no comparative result is
claimed for them.

A future comparison needs fixed task inputs and model settings, recorded mode
and tool access, held-out evaluation, repeated runs, and actual time/token
measurements for each condition. Eco is a workflow policy, not a measured
performance guarantee.

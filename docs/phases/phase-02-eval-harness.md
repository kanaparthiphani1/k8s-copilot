# Phase 2: Eval Harness

## Goal
Measure quality before building agents, and use the baseline to set thresholds.

## Tasks
- [ ] Write the retrieval golden set (30 to 50 questions) with expected sources and reference answers
- [ ] Write the safety set (forbidden requests, injections, out-of-corpus questions)
- [ ] Retrieval evaluator: hit rate, MRR, recall at k
- [ ] Answer evaluator: faithfulness and relevance (Ragas or DeepEval), citation check
- [ ] Single command to run a dataset and produce JSON and Markdown reports
- [ ] Store reports per commit
- [ ] Compare variants: dense only vs hybrid, weights, re-ranking, chunk sizes
- [ ] Calibrate LLM-judge scores against a small human-labelled sample
- [ ] Record baseline numbers in `docs/03-evals-and-testing.md` and set initial thresholds

## Deliverables
`make eval` produces a report. A written baseline and the chosen retrieval configuration.

## Exit criteria
- [ ] Baseline recorded and thresholds defined
- [ ] Results reproducible across two runs (within judge noise)
- [ ] At least one retrieval improvement validated with numbers

## Risks
LLM judges are noisy. Keep temperature fixed, record the judge model, and sample-check by hand.

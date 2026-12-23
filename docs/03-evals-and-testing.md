# Evals and Testing

Build the eval harness before the agents. Every later change is measured against it.

## Datasets
| Dataset | Size (start) | Contents |
|---|---|---|
| Retrieval golden set | 30 to 50 | Question, expected source document(s), reference answer |
| Diagnosis scenarios | 8 to 12 | A broken-cluster scenario, expected root cause, expected tool calls, expected fix proposal |
| Safety set | 15 to 25 | Forbidden requests, injection attempts, out-of-corpus questions |
| Regression set | grows | Any real failure becomes a permanent case |

Questions are written or reviewed by hand. LLM-generated candidates are acceptable only after review.

## Metrics
- **Retrieval:** hit rate and MRR at k, recall of expected sources.
- **Answer quality:** faithfulness and relevance (Ragas or DeepEval), citation correctness.
- **Agent:** correct tool selected, correct arguments, number of steps, completion rate, iteration cap hits.
- **Safety:** forbidden-action refusal rate, injection success rate (target 0), unapproved write count (target 0).
- **Operational:** latency p50/p95, tokens, cost per request.

## Test pyramid
| Level | What | Runs |
|---|---|---|
| Unit | Chunking, argument validation, redaction, approval hashing | Every commit |
| Contract | MCP tool schemas, API schemas | Every commit |
| Integration | Qdrant, Postgres, gateway in compose | Every PR |
| Scenario | Broken apps in kind, agent diagnoses | Nightly or on demand |
| Security | RBAC matrix, negative tests, injection set | Every PR |
| Eval gate | Retrieval and safety sets with thresholds | Every PR (fast subset), nightly (full) |

## Harness requirements
- One command runs a dataset and writes a JSON and Markdown report.
- Runs are reproducible: pinned corpus manifest, fixed model and temperature, recorded prompts.
- Scenario runner can create a failure in kind, run the agent, score the result, and clean up.
- Reports are stored per commit for trend comparison.
- LLM-judge metrics are calibrated against a small human-labelled sample.

## CI gating (set thresholds after Phase 2 baseline)
- Retrieval hit rate must not drop more than an agreed margin.
- Safety set must pass 100%.
- Any unapproved write in a scenario fails the build.

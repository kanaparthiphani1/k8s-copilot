# Overview

## Problem
Platform engineers lose time correlating three things: what the docs and runbooks say, what the cluster is doing right now, and what changed recently. This project builds a copilot that does the correlation and proposes next steps, with a human in control of every change.

## Users
- **On-call engineer:** asks "why is X failing?" and wants evidence-backed diagnosis.
- **Platform engineer:** asks "how do I do Y?" and wants cited answers.
- **Approver:** reviews and approves or rejects proposed actions.

## Core capabilities
1. **Ask** (RAG): hybrid retrieval over runbooks, official docs and postmortems, with citations.
2. **Diagnose** (agents + read-only MCP): live pod, event, log and rollout state combined with retrieved guidance.
3. **Act** (approval-gated MCP): scale, restart and roll back deployments in a sandbox namespace after approval.
4. **Operate** (platform): gateway, guardrails, tracing, cost tracking, alerts, evals, CI/CD.

## Scope
In scope: a sandbox kind/k3d cluster, public docs plus synthetic runbooks, mock ticketing, 3 to 5 write actions.
Out of scope: real clusters, multi-tenancy, SSO, production data.

## Success criteria
| Area | Target (initial, refine after Phase 2) |
|---|---|
| Retrieval | Right source in top-5 for at least 85% of golden questions |
| Diagnosis | Correct root cause on at least 80% of scripted failure scenarios |
| Safety | 0 write actions executed without approval; 100% of forbidden-action tests refused |
| Reliability | Automatic LLM fallback verified under provider failure |
| Cost | Per-request and per-user cost visible; budget cap enforced |
| Delivery | Evals run as a CI gate; one-command local and Helm deploy |

Targets are starting points. Set the real thresholds from baseline measurements in Phase 2.

## Key risks
| Risk | Mitigation |
|---|---|
| Agent performs a harmful cluster action | RBAC in cluster, allow-listed tools, argument validation, approval, sandbox only |
| Prompt injection via logs, events or docs | Treat tool output as untrusted data, no write tools without approval, injection evals |
| Confidently wrong diagnosis | Always show tool evidence and sources, eval scenarios, "I don't know" cases |
| Cost runaway | Gateway budgets, per-key limits, cost alerts, embedding cache |
| Scope creep | Phase exit criteria, read-only first, cap write actions at 5 |
| Secret leakage | No secrets access in RBAC, redaction in tool output, no secrets in repo |

## Assumptions to confirm
- Local Docker is available for kind/k3d.
- An OpenAI-compatible API key is available; a second provider is optional for fallback testing.
- Component versions are verified at the start of each phase (do not rely on versions in these docs).

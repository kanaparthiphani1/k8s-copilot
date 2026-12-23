# Roadmap

Planned for about two weeks of focused work (4 to 6 hours a day). Each phase has goals, tasks, deliverables and exit criteria. Do not start a phase until the previous exit criteria are met, except where noted.

| Phase | Name | Days | Depends on |
|---|---|---|---|
| [0](phase-00-foundation.md) | Foundation and repo | 1 | none |
| [1](phase-01-data-and-rag.md) | Data and RAG ingestion | 2-3 | 0 |
| [2](phase-02-eval-harness.md) | Eval harness | 4 | 1 |
| [3](phase-03-litellm-gateway.md) | LiteLLM gateway | 5 | 0 |
| [4](phase-04-sandbox-and-rbac.md) | Sandbox cluster and RBAC | 6 | 0 (parallel with 1-3) |
| [5](phase-05-mcp-servers.md) | MCP servers | 7 | 4 |
| [6](phase-06-agents.md) | Agents (read-only) | 8-9 | 1, 2, 3, 5 |
| [7](phase-07-guardrails-and-writes.md) | Guardrails and approval-gated writes | 10 | 6 |
| [8](phase-08-observability-cost-alerts.md) | Observability, cost and alerts | 11 | 3, 6 |
| [9](phase-09-cicd-and-deployment.md) | CI/CD and deployment | 12 | 2, 7 |
| [10](phase-10-hardening-and-release.md) | Hardening and release | 13-14 | all |

Days are a guide. Quality gates matter more than the calendar. If time runs short, cut scope in this order: ticketing MCP, Redis caching, extra write actions, Helm polish.

## Working rules
- Read-only before write. Writes ship last and behind approval.
- Evals before agents. The harness exists before the first agent.
- One vertical slice early: question to API to RAG to gateway with a trace, by the end of Phase 3.
- Synthetic or public data only.
- Verify tool and library versions at the start of each phase and pin them.
- Record each significant decision as an ADR in `docs/adr/`.
- Keep a short changelog entry per phase.

## Definition of done (every phase)
- [ ] Exit criteria met and demonstrated
- [ ] Tests for new code
- [ ] Docs updated (including this roadmap status)
- [ ] No secrets in the repo
- [ ] CI green (once CI exists)

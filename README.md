# K8s Ops Copilot

A production-grade, human-in-the-loop AI copilot for Kubernetes platform support. It answers operational questions using RAG over runbooks and docs plus live read-only cluster state, and can perform a small set of approved cluster actions in a sandbox.

> Status: planning. See [docs/phases/README.md](docs/phases/README.md) for the roadmap.

## Goals
- Answer Kubernetes and platform questions with cited sources and live evidence.
- Diagnose failures (OOMKilled, CrashLoopBackOff, ImagePullBackOff, failing probes) from cluster state plus runbooks.
- Execute a narrow, allow-listed set of write actions only after explicit human approval.
- Demonstrate production practices end to end: evals, observability, cost control, guardrails, CI/CD, deployment.

## Non-goals
- No access to real or shared clusters. Sandbox only (kind or k3d).
- No generic "run any kubectl command" tool.
- No use of employer data, systems or credentials.

## Documentation map
| Document | Purpose |
|---|---|
| [docs/00-overview.md](docs/00-overview.md) | Vision, scope, users, success criteria, risks |
| [docs/01-architecture.md](docs/01-architecture.md) | Components, data flow, tech stack |
| [docs/02-security-rbac.md](docs/02-security-rbac.md) | RBAC, guardrails, threat model |
| [docs/03-evals-and-testing.md](docs/03-evals-and-testing.md) | Eval datasets, metrics, test strategy |
| [docs/04-observability-and-cost.md](docs/04-observability-and-cost.md) | Tracing, metrics, alerts, cost tracking |
| [docs/phases/README.md](docs/phases/README.md) | Phase-wise roadmap with exit criteria |
| [docs/adr/](docs/adr/) | Architecture decision records |

## Planned repository layout
```
k8s-ops-copilot/
  apps/
    api/                 FastAPI service, LangGraph agents
    mcp_k8s_read/        Read-only Kubernetes MCP server
    mcp_k8s_write/       Approval-gated write MCP server
    mcp_tickets/         Ticketing MCP server (mock Jira)
  data/
    raw/                 Fetched public docs (not committed)
    synthetic/           Runbooks, incidents, cluster scenarios
  evals/                 Datasets, scorers, scenario harness
  infra/
    compose/             Local docker-compose
    kind/                Sandbox cluster config and broken sample apps
    helm/                Helm chart
    rbac/                Role, RoleBinding, policy manifests
  scripts/               Corpus fetch, ingestion, rbac checks
  docs/
```

## Phases at a glance
0. Foundation and repo
1. Data and RAG ingestion
2. Eval harness
3. LiteLLM gateway
4. Sandbox cluster and RBAC
5. MCP servers
6. Agents (read-only)
7. Guardrails and approval-gated writes
8. Observability, cost and alerts
9. CI/CD and deployment
10. Hardening and release

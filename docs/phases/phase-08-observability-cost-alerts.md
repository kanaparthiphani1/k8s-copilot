# Phase 8: Observability, Cost and Alerts

## Goal
See, measure and be alerted about behaviour, quality, safety and spend.

## Tasks
- [ ] OpenTelemetry instrumentation for API, agents and MCP servers with a shared correlation id
- [ ] Tracing backend (Langfuse or LangSmith) with spans for guardrails, retrieval, LLM calls, tool calls and approvals
- [ ] Prometheus metrics: request, error, latency, tokens, cost, fallback rate, cache share, guardrail blocks, approvals, writes
- [ ] Grafana dashboards: service health, LLM, agent quality, safety (see `docs/04-observability-and-cost.md`)
- [ ] Cost per request attached to traces from gateway data; cost by agent, model, user, day
- [ ] Alertmanager rules for the starting alert set
- [ ] Runbook per alert in `docs/runbooks/`
- [ ] Structured JSON logs with redaction
- [ ] Retention settings for traces and audit data
- [ ] Alert drills: trigger each alert deliberately and verify routing

## Deliverables
Dashboards in version control, alert rules in version control, runbooks written.

## Exit criteria
- [ ] One trace shows a full request from API to tool call
- [ ] Cost per request is visible and matches gateway totals within tolerance
- [ ] Every alert in the starting set has been triggered at least once in a drill
- [ ] No secrets or raw PII in logs or traces (spot-check)

# Observability, Cost and Alerts

## Signals
| Signal | What | Tooling (decide in Phase 8) |
|---|---|---|
| Traces | Full request: guardrails, retrieval, each LLM call, each tool call, approvals | OpenTelemetry plus Langfuse or LangSmith |
| Metrics | Request rate, error rate, latency, tokens, cost, guardrail blocks, approval counts | Prometheus, Grafana |
| Logs | Structured JSON with request id, user id, trace id | Loki or container logs |
| Audit | Every proposal, approval, rejection and write | Postgres table |

Every request carries a correlation id propagated through API, agents, gateway and MCP servers.

## Cost tracking
- All LLM and embedding calls go through the LiteLLM gateway, which records tokens and cost per virtual key.
- Virtual keys per environment and per user or agent role, with budgets and rate limits.
- Cost per request is attached to the trace. Dashboards show cost by agent, model, user and day.
- Embedding cache keyed by content hash avoids paying twice for unchanged chunks.
- Prompt structure keeps static content first to benefit from provider prompt caching (see course Part 6). Track cached token share.

## Dashboards
1. **Service health:** traffic, errors, latency, saturation.
2. **LLM:** tokens, cost, model mix, fallback rate, cache hit share.
3. **Agent quality:** iterations per request, cap hits, tool error rate, retrieval hit proxy.
4. **Safety:** guardrail blocks, injection detections, pending approvals, writes executed.

## Alerts (starting set)
| Alert | Condition (tune later) |
|---|---|
| High error rate | 5xx above threshold for several minutes |
| High latency | p95 above target |
| Gateway fallback spike | Fallback rate elevated, indicates provider trouble |
| Cost burn | Hourly or daily spend above budget fraction |
| Budget exhausted | Virtual key near or at budget |
| Write action executed | Any write, informational and high-visibility |
| Approval rejected or expired spike | Unusual rejection rate |
| Guardrail block spike | Possible attack or regression |
| Eval regression | Nightly eval below threshold |
| Dependency down | Qdrant, Postgres, gateway, MCP servers health checks |

Each alert has a runbook entry in `docs/runbooks/` (created in Phase 8) describing impact, diagnosis and action.

## Data hygiene
- Redact secrets and PII before logging prompts and tool output.
- Define retention for traces and audit data.

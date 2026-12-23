# Architecture

## High-level
```
                    +------------------+
 User / UI  ------> |  API (FastAPI)   |
                    |  auth, streaming |
                    +--------+---------+
                             |
                    +--------v---------+        +-----------------+
                    |   Coordinator    |<------>| Postgres        |
                    |   (LangGraph)    |        | state, audit    |
                    +----+--------+----+        +-----------------+
                         |        |
              +----------+        +-----------+
              |                               |
      +-------v-------+               +-------v--------+
      |  Docs agent   |               | Cluster agent  |
      |  (RAG)        |               | (MCP tools)    |
      +-------+-------+               +---+--------+---+
              |                           |        |
      +-------v-------+          +--------v--+  +--v-----------+
      |   Qdrant      |          | MCP read  |  | MCP write    |
      | dense + BM25  |          | (reader   |  | (operator SA,|
      +---------------+          |  SA)      |  |  approval)   |
                                 +-----+-----+  +------+-------+
                                       |               |
                                  +----v---------------v----+
                                  |  Sandbox cluster (kind) |
                                  +-------------------------+

 All LLM and embedding calls  --->  LiteLLM gateway  --->  providers
 All components               --->  OpenTelemetry / Prometheus / tracing
```

## Components
| Component | Responsibility |
|---|---|
| API | HTTP and streaming interface, request identity, rate limiting, input guardrails |
| Coordinator | Plans, delegates to workers, reviews results, decides final answer (pattern from course Part 5) |
| Docs agent | Retrieval, re-ranking, cited answers |
| Cluster agent | Calls MCP tools for live state, proposes actions |
| MCP read server | Read-only tools, uses the `copilot-reader` identity, redacts sensitive output |
| MCP write server | Allow-listed mutating tools, uses the `copilot-operator` identity, only executes approved actions |
| Ticketing MCP | Mock Jira create/update, approval gated |
| LiteLLM gateway | Single entry for all model calls: routing, fallback, virtual keys, budgets, rate limits |
| Qdrant | Hybrid vector store for chunks and metadata |
| Postgres | LangGraph checkpointer, approval records, audit log |
| Redis (optional) | Response cache, rate limiting |
| Observability stack | Traces, metrics, logs, dashboards, alerts |

## Key flows
**Ask:** API, input guardrails, coordinator, docs agent, retrieval, answer with citations, output guardrails.

**Diagnose:** coordinator plans, cluster agent calls read tools, docs agent retrieves matching runbook, coordinator combines evidence and sources.

**Act:** agent proposes an action, API returns a pending approval, a human approves or rejects, the write MCP server validates arguments and executes with the operator identity, result and audit record are stored. The agent never holds approval authority.

## Design decisions (see ADRs)
- Agents orchestrate with LangGraph and Postgres checkpointing ([ADR-0001](adr/0001-core-stack.md)).
- Read and write tools live in separate servers with separate identities ([ADR-0002](adr/0002-split-read-write-mcp.md)).
- All LLM traffic goes through the gateway ([ADR-0003](adr/0003-llm-gateway.md)).

## Tech stack
| Layer | Choice | Notes |
|---|---|---|
| Language | Python 3.13 | Matches the course project |
| API | FastAPI | |
| Agents | LangGraph | Reuse course patterns |
| Tools | FastMCP | Already used in the course repo |
| Vector store | Qdrant | Native hybrid search; pgvector is the alternative |
| Gateway | LiteLLM proxy | |
| Observability | OpenTelemetry, Prometheus, Grafana, Langfuse or LangSmith | Choose tracing backend in Phase 8 |
| Cluster | kind or k3d | Sandbox only |
| Packaging | Docker, Helm | |
| CI/CD | GitHub Actions or Jenkins | Decide in Phase 9 |
| Evals | Ragas / DeepEval plus custom scenario harness | |

Versions are intentionally unspecified. Pin them in `pyproject.toml` and the Helm chart during Phase 0 and Phase 9.

# Phase 5: MCP Servers

## Goal
Safe, well-specified tool servers for cluster state and tickets.

## Read server (`apps/mcp_k8s_read`)
Identity: `copilot-reader`.

| Tool | Notes |
|---|---|
| `list_pods(namespace)` | Status, restarts, age |
| `describe_pod(namespace, name)` | Events and container states; env values redacted |
| `get_pod_logs(namespace, name, container, tail)` | Tail limit, size cap, secret-pattern redaction |
| `get_events(namespace)` | Recent warning events |
| `list_deployments(namespace)` / `get_rollout_status` | Replicas, conditions, revision |
| `get_deploy_history(namespace, name)` | Recent revisions |

## Ticketing server (`apps/mcp_tickets`)
Mock Jira backed by local JSON or SQLite: search, get, create (approval gated), comment.

## Write server (`apps/mcp_k8s_write`)
Built in Phase 7. Only the contract is defined here.

## Tasks
- [ ] Tool schemas with strict argument validation (namespace allow-list, name patterns, limits)
- [ ] Output redaction layer shared by all tools
- [ ] Timeouts, pagination and output size caps
- [ ] Structured errors that distinguish `Forbidden`, `NotFound` and `Invalid`
- [ ] Tool descriptions written for LLM use, with examples
- [ ] Contract tests per tool; integration tests against the kind cluster
- [ ] Health endpoint and structured logs with correlation id
- [ ] Containerize each server

## Exit criteria
- [ ] Every tool tested against the sandbox scenarios
- [ ] Attempts to read secrets or other namespaces fail
- [ ] Redaction verified with seeded fake secrets in env vars and logs
- [ ] No generic command execution tool exists

## Notes
Verify the current MCP SDK and FastMCP APIs at the start of the phase. Evaluate existing open-source Kubernetes MCP servers, but prefer owning the tool surface.

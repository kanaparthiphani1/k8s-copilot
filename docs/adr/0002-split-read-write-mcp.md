# ADR-0002: Separate Read and Write MCP Servers

Status: Proposed
Date: 2026-12-23

## Context
The copilot reads cluster state and, with approval, changes it. A single server with one identity would give the read path write capability.

## Decision
Two MCP servers, each with its own Kubernetes ServiceAccount: a read server (`copilot-reader`) and a write server (`copilot-operator`). Only the write server can mutate, only for allow-listed actions, and only on approved, hash-matched requests.

## Consequences
- A compromise or bug in the read path cannot change the cluster.
- Permissions are enforced by RBAC, independent of prompts.
- More components to deploy and test.

## Alternatives considered
One server with per-tool checks (rejected: weaker isolation); a generic kubectl tool (rejected: unbounded capability).

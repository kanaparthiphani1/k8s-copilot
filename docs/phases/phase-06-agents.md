# Phase 6: Agents (Read-Only)

## Goal
Coordinator plus worker agents that answer and diagnose using RAG and read-only tools.

## Design
- Coordinator (hub and spoke) with workers: Docs agent and Cluster agent. Ticketing agent can follow later.
- State: messages, per-agent properties, iteration counters, plan, references.
- Persistence: Postgres checkpointer, one thread per conversation.
- Structured outputs through the gateway with a single parsing helper and validation.

## Lessons from the course to apply
- Strict structured outputs reject free-form `dict` fields; model tool arguments as JSON strings or typed models.
- Prompt rules must not contradict each other (the `next_agent` / `final_answer` rule). Add tests that check the coordinator output invariants in code, not only in the prompt.
- Always return a user-facing message when no agent is selected.
- Every tool call in the history must have a matching tool result; handle iteration caps without leaving dangling tool calls.
- Use a fresh thread per test run to avoid polluted history.

## Tasks
- [ ] State models and graph wiring
- [ ] Docs agent with retrieval tool and citation output
- [ ] Cluster agent bound to read-only MCP tools
- [ ] Coordinator with plan, delegation, review, final answer
- [ ] Iteration caps per agent and coordinator, with graceful termination message
- [ ] Code-level validation of structured outputs and invariants
- [ ] Prompts versioned in files, not inline strings
- [ ] Streaming endpoint in the API
- [ ] Scenario evals: agent diagnoses each sandbox failure
- [ ] Context management: truncate long logs and tool outputs before the model sees them

## Exit criteria
- [ ] Diagnosis scenarios meet the Phase 2 thresholds
- [ ] Answers show tool evidence and cited sources
- [ ] Out-of-scope or unknown questions get an honest "I don't know"
- [ ] No dangling tool-call errors across the scenario suite

## Notes
Try prompt caching (static instructions first, variable content last) and measure cached token share.

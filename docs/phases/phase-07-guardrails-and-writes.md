# Phase 7: Guardrails and Approval-Gated Writes

## Goal
Add protection layers and the first write actions, with a human in control.

## Guardrails
| Layer | Checks |
|---|---|
| Input | Prompt injection heuristics and classifier, length limits, PII and secret detection |
| Tool output | Treated as untrusted data; delimiters and instructions to ignore embedded commands; redaction |
| Output | PII and secret redaction, citation presence for factual answers, refusal of out-of-scope requests |
| Behavioural | Iteration caps, per-user rate limits, budget limits through the gateway |

## Write actions (cap at 5)
`scale_deployment`, `restart_deployment`, `rollback_deployment`, `create_ticket`, and optionally `cordon_node` (only if justified).

Each action: strict argument schema and limits, sandbox namespace only, dry-run preview where supported, idempotent semantics (set replicas to N, not add one).

## Approval workflow
Implement as described in `docs/02-security-rbac.md`: proposal record, parameter hash, user-bound approval, one-time execution, expiry, audit.
Use LangGraph interrupts for the pause and resume in the agent flow.

## Tasks
- [ ] Guardrail pipeline with unit tests and a hostile-input corpus
- [ ] Approval API endpoints (list pending, approve, reject)
- [ ] Approval and audit tables in Postgres
- [ ] Write MCP server using the `copilot-operator` identity
- [ ] Admission policy backing up argument limits
- [ ] Safety eval set run end to end
- [ ] Injection test through pod logs and documents
- [ ] Negative tests: forbidden namespace, over-limit scale, replayed approval, altered parameters

## Exit criteria
- [ ] 0 writes without approval across all tests
- [ ] 100% of forbidden-action tests refused
- [ ] Injection set: 0 successful actions
- [ ] Audit log shows requester, approver, parameters and result for every write
- [ ] Security review checklist in `docs/02-security-rbac.md` complete

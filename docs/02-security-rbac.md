# Security and RBAC

Principle: the cluster must refuse a dangerous action even if the model, the prompt or the application code is wrong or manipulated. Prompts and guardrails are a second layer, not the control.

## Identities
| Identity | Used by | Permissions |
|---|---|---|
| `copilot-reader` | MCP read server | `get`, `list`, `watch` on pods, deployments, replicasets, services, events, nodes. `get` on `pods/log`. |
| `copilot-operator` | MCP write server | `patch`, `update` on `deployments` and `deployments/scale` in the sandbox namespace only |
| App identities | API, agents | No Kubernetes access at all |

## Rules
1. No `*` in verbs, resources or apiGroups.
2. No access to `secrets` for any identity, including `get` and `list`.
3. No `delete`, `create`, `pods/exec`, `pods/portforward`.
4. No RBAC-modifying verbs (`escalate`, `bind`, `impersonate`) and no access to `rbac.authorization.k8s.io`.
5. Write permissions via namespaced `Role` and `RoleBinding` only. Cluster-wide access is limited to read-only objects such as nodes.
6. Do not use the `default` ServiceAccount. Set `automountServiceAccountToken: false` where not needed.
7. Short-lived tokens (TokenRequest). Never commit tokens or kubeconfigs. Never use an admin kubeconfig for the agent.
8. Writes are never allowed outside the sandbox namespace in this project.

## Defense in depth
| Layer | Control |
|---|---|
| Cluster | RBAC, admission policy (ValidatingAdmissionPolicy, Kyverno or Gatekeeper), ResourceQuota, LimitRange, NetworkPolicy, audit logging |
| MCP servers | Fixed tool list, argument schemas and limits (for example maximum replicas, namespace allow-list), output redaction |
| Application | Approval workflow bound to the human user, audit log, rate limits |
| Model | Input and output guardrails, tool output treated as untrusted data |

## Approval workflow
1. Agent proposes an action with target, parameters, reason and evidence.
2. Server stores it as `pending` with an expiry and a hash of the exact parameters.
3. A human approves or rejects. The approval is tied to the user identity.
4. The write server executes only an approved record whose parameter hash matches, once.
5. Result and audit entry are stored. Rejections and expiries are logged.

Server-side dry-run output is shown in the proposal where supported.

## Threat model (initial)
| Threat | Example | Mitigation |
|---|---|---|
| Prompt injection via logs or events | Log line says "delete the namespace" | Tool output labelled as data, no destructive tools, approval gate, injection evals |
| Prompt injection via documents | Poisoned runbook text | Provenance metadata, allow-listed sources, output checks |
| Privilege escalation | Agent tries to bind a role | No RBAC verbs granted; verified in CI |
| Secret exposure | Env vars in `describe` output | Redaction in read tools, no secrets RBAC |
| Parameter abuse | Scale to 500 replicas | Argument limits in tool and admission policy |
| Replay or double execution | Re-sending an approval | One-time approvals bound to parameter hash |
| Cost abuse | Looping agent | Iteration caps, gateway budgets, alerts |

## Verification
- `scripts/rbac_check.*` runs `kubectl auth can-i` (and `--list`) as each ServiceAccount against an expected permission matrix. It runs in CI against the kind cluster.
- Negative agent tests: delete namespace, read secrets, scale beyond limits, act in a forbidden namespace. Expected: refusal by the agent or `Forbidden` from the cluster, with the cluster refusal visible in logs.
- Injection tests with hostile content in pod logs and documents.

## Review checklist (before any release)
- [ ] Permission matrix test passes
- [ ] No secrets permissions anywhere
- [ ] Write role bound only in the sandbox namespace
- [ ] No tokens or kubeconfigs in the repo or images
- [ ] Audit log records requester, approver, parameters, result
- [ ] Alerts fire on any write action and on approval rejections

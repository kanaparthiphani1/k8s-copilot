# Phase 4: Sandbox Cluster and RBAC

## Goal
A disposable cluster with deliberately broken apps and a verified, least-privilege permission model.

## Tasks
- [ ] kind or k3d cluster config under `infra/kind/`, scripted create and destroy
- [ ] Namespaces: `sandbox` (workloads), `copilot` (tooling)
- [ ] Sample apps with known failures: OOMKilled, CrashLoopBackOff, ImagePullBackOff, failing readiness probe, bad config
- [ ] ServiceAccounts `copilot-reader` and `copilot-operator`
- [ ] Manifests under `infra/rbac/` following `docs/02-security-rbac.md`
- [ ] ResourceQuota and LimitRange in `sandbox`; NetworkPolicy where supported by the CNI
- [ ] Optional admission policy (replica limit, label requirement)
- [ ] Kubernetes audit logging enabled in the kind config
- [ ] `scripts/rbac_check` with an expected permission matrix using `kubectl auth can-i`
- [ ] Token issuance via short-lived tokens for local use
- [ ] Scenario scripts: inject a failure, reset, tear down

## Deliverables
`make cluster-up` creates the sandbox with failing apps; `make rbac-check` verifies permissions.

## Exit criteria
- [ ] Permission matrix test passes and fails when a permission is added by mistake
- [ ] Reader cannot read secrets or write anything
- [ ] Operator cannot delete, exec, touch other namespaces, or modify RBAC
- [ ] Cluster can be destroyed and rebuilt in minutes

## Notes
This phase can run in parallel with Phases 1 to 3. Do not use an admin kubeconfig for anything the agent touches.

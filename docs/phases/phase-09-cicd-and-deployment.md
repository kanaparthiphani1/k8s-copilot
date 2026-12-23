# Phase 9: CI/CD and Deployment

## Goal
Automated build, test, evaluation and deployment with the same artifacts locally and in a cluster.

## Pipeline stages
1. Lint, format, type check
2. Unit and contract tests
3. Secret scan and dependency vulnerability scan
4. Build images (multi-stage, non-root user, pinned base images)
5. Image scan
6. Integration tests (Compose or kind)
7. RBAC permission matrix check
8. Eval gate: fast retrieval and safety subset on PRs; full suite nightly
9. Publish images with immutable tags (commit sha)
10. Deploy to the sandbox cluster with Helm; smoke test; automatic rollback on failure

CI platform (GitHub Actions or Jenkins) is chosen here and recorded as an ADR.

## Helm chart (`infra/helm/`)
- Deployments for API and MCP servers with resource requests and limits, probes, security context (non-root, read-only root filesystem, dropped capabilities)
- ServiceAccounts, Role and RoleBinding from `infra/rbac/`
- ConfigMaps and Secrets (secret values from a secret manager or sealed secrets, never in values files)
- NetworkPolicies, PodDisruptionBudget, HorizontalPodAutoscaler for the API
- Values per environment (`local`, `sandbox`)
- Ingress or port-forward instructions

## Tasks
- [ ] Dockerfiles for each app
- [ ] CI workflow implementing the stages above
- [ ] Helm chart with `helm lint` and template tests
- [ ] Deployment script and rollback procedure
- [ ] Release tagging and changelog
- [ ] Documented secret handling

## Exit criteria
- [ ] A merge to main builds, tests, evaluates and deploys to the sandbox without manual steps
- [ ] A failing eval or RBAC check blocks the pipeline (demonstrate once)
- [ ] Rollback tested
- [ ] Images run as non-root and pass the scan thresholds you set

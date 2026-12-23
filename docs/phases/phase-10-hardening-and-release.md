# Phase 10: Hardening and Release

## Goal
Prove resilience, close gaps, and package the project.

## Tasks
- [ ] Failure injection: provider outage, Qdrant down, Postgres down, MCP server crash, slow tools, cluster API errors; verify graceful behaviour and alerts
- [ ] Load test the API with realistic mixes; record latency and cost at several concurrency levels
- [ ] Review timeouts, retries and circuit breaking; remove retry storms
- [ ] Re-run the full security checklist and threat model; update both
- [ ] Re-run all evals; record final numbers and compare with the baseline
- [ ] Backup and restore test for Postgres and Qdrant
- [ ] Dependency and image updates; re-scan
- [ ] Documentation pass: architecture diagram current, runbooks complete, quickstart tested on a clean machine
- [ ] Demo script: three scenarios (ask, diagnose, approved fix)
- [ ] Write-up: decisions, results, lessons learned, known limitations
- [ ] Tag release `v0.1.0`

## Exit criteria
- [ ] All earlier exit criteria still hold
- [ ] Failure drills documented with outcomes
- [ ] A new person can follow the README and demo without help
- [ ] Known limitations and next steps listed honestly

## Stretch ideas (only if time remains)
Multi-cluster read access, GitOps integration (propose a pull request instead of mutating the cluster), A2A-based agent separation, feedback loop that turns thumbs-down into regression cases.

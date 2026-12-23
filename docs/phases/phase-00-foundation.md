# Phase 0: Foundation and Repo

## Goal
A clean, reproducible project skeleton that every later phase builds on.

## Tasks
- [ ] Initialize git, `.gitignore` (include `data/raw/`, `.env`, kubeconfigs, `*.pem`)
- [ ] Python project with `uv`, pinned dependencies, `pyproject.toml`, lockfile
- [ ] Workspace layout from the README
- [ ] Typed settings with `pydantic-settings`; `.env.example` with no real values
- [ ] Docker Compose with Postgres and Qdrant (health checks, named volumes)
- [ ] FastAPI skeleton: `/health`, `/ready`, structured JSON logging, request id middleware
- [ ] Lint, format and type checks (ruff, mypy or pyright), pre-commit hooks
- [ ] pytest setup with a first test
- [ ] Makefile or task runner for common commands
- [ ] ADR-0001 accepted (core stack)

## Deliverables
Running `make up` starts dependencies; the API starts and answers `/health`.

## Exit criteria
- [ ] Fresh clone to running API in under 10 minutes using the README
- [ ] Lint, type check and tests pass locally
- [ ] No secrets committed (verify with a secret scanner)

## Risks
Dependency conflicts (course project pins `mcp>=1.24,<2`); resolve early and record versions.

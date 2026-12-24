COMPOSE = docker compose --env-file .env -f infra/compose/docker-compose.yml

.PHONY: up down ingest test lint typecheck check fetch

up:
	$(COMPOSE) up -d --wait

down:
	$(COMPOSE) down

ingest:
	uv run python -m scripts.ingest

test:
	uv run pytest

lint:
	uv run ruff check . && uv run ruff format --check .

typecheck:
	uv run pyright

check: lint typecheck test

fetch:
	uv run python -m k8s_copilot.ingestion.fetch
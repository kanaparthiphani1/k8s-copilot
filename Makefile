COMPOSE = docker compose --env-file .env -f infra/compose/docker-compose.yml

.PHONY: up down ingest test lint typecheck check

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
# Phase 3: LiteLLM Gateway

## Goal
One controlled entry point for all model traffic, with fallback, budgets and cost data.

## Tasks
- [ ] Run the LiteLLM proxy in Compose with its own database
- [ ] Define model aliases (for example `chat-default`, `chat-fallback`, `embed-default`) so application code never hardcodes providers
- [ ] Fallback chain between at least two providers (or two models)
- [ ] Virtual keys per environment and role, each with budget and rate limit
- [ ] Master key and provider keys supplied via environment or secret store, never committed
- [ ] Route embeddings and chat through the gateway; switch ingestion and retrieval to use it
- [ ] Retries, timeouts and a request-size limit
- [ ] Health and readiness checks
- [ ] Failure test: block the primary provider, verify fallback and record the behaviour
- [ ] ADR-0003 accepted

## Deliverables
All application LLM calls use the gateway base URL and a virtual key.

## Exit criteria
- [ ] Killing the primary provider still returns answers via fallback
- [ ] Exceeding a key budget returns a clear, handled error
- [ ] Per-key spend visible in the gateway
- [ ] No provider keys in application config

## Notes
Structured output differs across providers. Keep the response parsing in one helper and test it against each fallback model; add validation and retry on malformed output.
Verify gateway configuration options against current documentation at the start of the phase.

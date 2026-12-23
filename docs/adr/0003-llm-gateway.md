# ADR-0003: LLM Gateway for All Model Calls

Status: Proposed
Date: 2026-12-23

## Context
The system depends on external model providers, needs cost visibility and budgets, and should survive a provider outage. The course covers LiteLLM routing and fallback.

## Decision
All chat and embedding calls go through a LiteLLM proxy using model aliases and virtual keys. Application code does not hold provider keys or hardcode provider model names.

## Consequences
- Central fallback, budgets, rate limits and spend data.
- Added hop and a component to operate and secure.
- Structured output behaviour can differ per provider, so parsing and validation live in one helper and are tested against each fallback model.

## Alternatives considered
Direct provider SDK calls (no central control); LiteLLM as an in-process library only (no shared budgets or keys).

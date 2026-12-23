# ADR-0001: Core Stack

Status: Proposed
Date: 2026-12-23

## Context
The project needs RAG, multi-agent orchestration with human approval, and persistence, built by one person in about two weeks. The course project already demonstrates Python, FastAPI, LangGraph, Qdrant, Postgres and FastMCP.

## Decision
Python, FastAPI, LangGraph with a Postgres checkpointer, Qdrant for hybrid retrieval, FastMCP for tool servers.

## Consequences
- Reuses patterns already understood, so time goes to production concerns.
- Qdrant adds a service but provides native hybrid search. Alternative: pgvector in Postgres (fewer services, weaker built-in hybrid search). Revisit if operational overhead matters.
- LangGraph interrupts support the approval flow.

## Alternatives considered
pgvector only; a different agent framework; a managed vector database. Not chosen to limit new learning surface.

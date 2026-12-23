# Phase 1: Data and RAG Ingestion

## Goal
A searchable, versioned corpus with hybrid retrieval and citations.

## Sources
| Source | How | Notes |
|---|---|---|
| Kubernetes, Helm, Prometheus, Jenkins docs | Shallow clone of doc repos, keep Markdown | Record license per source |
| Public postmortems | Small, polite fetch (50 to 100 pages) converted to Markdown | Respect terms and robots.txt |
| Synthetic runbooks | 5 to 10 hand-written runbooks for fictional services | Ground truth for evals |
| Synthetic incidents and tickets | JSON or Markdown | Used by scenarios and the mock ticketing server |

Raw data is not committed. A fetch script and a manifest are.

## Tasks
- [ ] `scripts/fetch_corpus` that clones or downloads sources into `data/raw/` and writes a manifest (source URL, license, commit or date)
- [ ] Cleaning: strip front matter and navigation, keep title and URL
- [ ] Heading-aware chunking with size cap and small overlap
- [ ] Metadata per chunk: `source_url`, `title`, `section`, `doc_type`, `license`, `ingested_at`, `content_hash`
- [ ] Embedding via the gateway when available (direct provider in the meantime), with a content-hash cache
- [ ] Qdrant collection with dense and sparse (BM25) vectors, payload indexes on filter fields
- [ ] Idempotent ingestion: stable ids from content hash, upsert, rerunnable
- [ ] Retrieval function: hybrid search, optional re-ranking, metadata filters
- [ ] Citations returned with each result
- [ ] Spot-check retrieval on at least 10 questions

## Deliverables
`make ingest` builds or updates the collection; `retrieve(query)` returns chunks with sources.

## Exit criteria
- [ ] Re-running ingestion creates no duplicates and re-embeds nothing unchanged
- [ ] Manifest documents what is in the corpus
- [ ] Manual check: right source appears in the top 5 for the spot-check questions

## Notes
Course lesson: keyword-heavy matches can outrank the right result (laptop stands vs laptops). Plan to test weights, re-ranking and filters in Phase 2.

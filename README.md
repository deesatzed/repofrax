# Repofrax

Repofrax is a standalone extraction of the CAM-Pulse idea: mine repositories for reusable software methodologies, group them into approved families, and retrieve exact plus nearby useful families with graph expansion.

It is intentionally small and testable. The first version uses a JSON store and deterministic lexical retrieval so it can run locally without API keys, embeddings, or a database.

## Why Use It

- Mine a repo or folder into reusable methodology records.
- Group methodology records into families with approval state.
- Search for build help using approved family-first retrieval.
- Expand direct matches into graph-neighbor families using shared source, category, language, split origin, and lexical overlap.
- Return explainable reasons for every graph-expanded result.

## Install

```bash
python -m pip install -e ".[dev]"
```

Optional API support:

```bash
python -m pip install -e ".[api,dev]"
```

## Quick Start

Seed a small store:

```bash
repofrax seed --store examples/store.json
```

Search with graph expansion:

```bash
repofrax search "silent health watch command" --store examples/store.json --graph-expand
```

Mine a local repo into the store:

```bash
repofrax mine /path/to/repo --store examples/store.json --source my-repo
```

Serve the API:

```bash
repofrax serve --store examples/store.json --host 127.0.0.1 --port 8088
```

Then query:

```bash
curl "http://127.0.0.1:8088/search?q=fuzzy%20filter%20validation&graph_expand=true"
```

## Readiness Boundary

This repo is the standalone app shell. It has the graph-expanded nearby-family logic, CLI, API adapter, tests, and a local JSON store. It does not yet include CAM-Pulse's full OpenRouter mining reviewer, receipts, dashboard, or benchmark corpus.

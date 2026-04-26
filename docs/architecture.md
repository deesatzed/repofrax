# Architecture

Repofrax has four small layers:

- `JsonStore`: durable local store for methodologies, families, and memberships.
- `miner`: deterministic local repo miner that extracts methodology records from file paths and snippets.
- `retrieval`: lexical row search, family aggregation, and graph-expanded neighbor discovery.
- `api` and `cli`: adapters over the same store and retrieval functions.

Graph expansion is intentionally explainable. A direct family result can pull in nearby families when the edge has enough evidence:

- Same split origin.
- Shared source repo.
- Shared category.
- Shared language or brain.
- Lexical overlap across family and methodology text.

The output keeps `source` and `graph_reasons` so users can audit why a nearby family was returned.

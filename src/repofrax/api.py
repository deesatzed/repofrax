"""Optional FastAPI adapter."""

from __future__ import annotations

from pathlib import Path

from repofrax.miner import mine_repo
from repofrax.retrieval import search_families
from repofrax.seed import seed_store
from repofrax.store import JsonStore


def create_app(store_path: Path):
    try:
        from fastapi import FastAPI
    except ImportError as exc:
        raise RuntimeError("Install API extras first: python -m pip install -e '.[api]'") from exc

    app = FastAPI(title="Repofrax", version="0.1.0")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/seed")
    def seed():
        store = seed_store()
        store.save(store_path)
        return {
            "status": "ok",
            "methodologies": len(store.methodologies),
            "families": len(store.families),
        }

    @app.post("/mine")
    def mine(repo: str, source: str | None = None, max_files: int = 80):
        store = JsonStore.load(store_path)
        report = mine_repo(repo, store, source=source, max_files=max_files)
        store.save(store_path)
        return report

    @app.get("/search")
    def search(
        q: str,
        limit: int = 5,
        graph_expand: bool = True,
        approved_only: bool = True,
    ):
        store = JsonStore.load(store_path)
        results = search_families(
            store,
            q,
            limit=limit,
            approved_only=approved_only,
            graph_expand=graph_expand,
        )
        return {
            "query": q,
            "count": len(results),
            "results": [result.to_dict() for result in results],
        }

    return app

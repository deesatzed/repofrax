"""Repofrax command-line interface."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from repofrax.api import create_app
from repofrax.miner import mine_repo
from repofrax.retrieval import search_families
from repofrax.seed import seed_store
from repofrax.store import JsonStore


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="repofrax")
    sub = parser.add_subparsers(dest="command", required=True)

    seed = sub.add_parser("seed", help="Write deterministic demo data.")
    seed.add_argument("--store", default="repofrax_store.json")

    mine = sub.add_parser("mine", help="Mine a local repo into the store.")
    mine.add_argument("repo")
    mine.add_argument("--store", default="repofrax_store.json")
    mine.add_argument("--source", default=None)
    mine.add_argument("--max-files", type=int, default=80)

    search = sub.add_parser("search", help="Search approved methodology families.")
    search.add_argument("query")
    search.add_argument("--store", default="repofrax_store.json")
    search.add_argument("--limit", type=int, default=5)
    search.add_argument("--graph-expand", action="store_true")
    search.add_argument("--include-provisional", action="store_true")
    search.add_argument("--json", action="store_true")

    serve = sub.add_parser("serve", help="Serve the optional FastAPI app.")
    serve.add_argument("--store", default="repofrax_store.json")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8088)

    args = parser.parse_args(argv)

    if args.command == "seed":
        store = seed_store()
        store.save(args.store)
        print(f"wrote {args.store}")
        return 0

    if args.command == "mine":
        store = JsonStore.load(args.store)
        report = mine_repo(
            args.repo,
            store,
            source=args.source,
            max_files=args.max_files,
        )
        store.save(args.store)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0

    if args.command == "search":
        store = JsonStore.load(args.store)
        results = search_families(
            store,
            args.query,
            limit=args.limit,
            approved_only=not args.include_provisional,
            graph_expand=args.graph_expand,
        )
        payload = {
            "query": args.query,
            "count": len(results),
            "results": [result.to_dict() for result in results],
        }
        if args.json:
            print(json.dumps(payload, indent=2, sort_keys=True))
        else:
            for idx, result in enumerate(results, start=1):
                family = result.family
                label = family.barcode if family else result.key
                reasons = ", ".join(result.graph_reasons) if result.graph_reasons else "direct"
                print(f"{idx}. {label} score={result.score:.3f} source={result.source}")
                print(f"   {result.representative.problem}")
                print(f"   reasons: {reasons}")
        return 0

    if args.command == "serve":
        try:
            import uvicorn
        except ImportError as exc:
            raise SystemExit("Install API extras first: python -m pip install -e '.[api]'") from exc
        app = create_app(Path(args.store))
        uvicorn.run(app, host=args.host, port=args.port)
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())

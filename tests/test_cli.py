import json
from pathlib import Path

from repofrax.cli import main


def test_cli_seed_and_search(tmp_path: Path, capsys):
    store = tmp_path / "store.json"

    assert main(["seed", "--store", str(store)]) == 0
    assert store.exists()
    capsys.readouterr()

    assert main(
        [
            "search",
            "silent health watch command",
            "--store",
            str(store),
            "--graph-expand",
            "--json",
        ]
    ) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["count"] >= 2
    assert any(result["source"] == "graph" for result in payload["results"])

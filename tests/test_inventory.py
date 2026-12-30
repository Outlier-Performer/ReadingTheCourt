"""Optional private-cache verification across every indexed run."""

import json
import pytest
from readingthecourt.viewer import CACHE, read_run


@pytest.mark.skipif(not (CACHE / "catalog.json").exists(), reason="no local catalog")
def test_archive_index():
    catalog = json.loads((CACHE / "catalog.json").read_text())
    assert len({g["game"] for g in catalog}) == len(catalog)
    for g in catalog:
        folder = CACHE / g["game"]
        index = json.loads((folder / "index.json").read_text())
        assert g == index["stats"]
        assert sum(r["size"] for r in index["runs"]) == g["usable"]
        for r in index["runs"]:
            rows = read_run(folder, r)
            assert len(rows) == r["size"] and rows[0][0] == r["ms"]
            assert all(0 < b[0] - a[0] <= 60 for a, b in zip(rows, rows[1:]))
            teams = [index["roster"][str(p[1])][2] for p in rows[0][4] if p[1] != -1]
            assert sorted(teams.count(t) for t in set(teams)) == [5, 5], (g, r)

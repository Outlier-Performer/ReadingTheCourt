"""Optional local download. Verify each public archive against the README Git tree."""

import hashlib
import json
from pathlib import Path
import subprocess
from urllib.parse import quote

TREE = "f7d4cf2c7e607029abfd5715a0d4073bedae328e"
root = Path("data/raw")
root.mkdir(parents=True, exist_ok=True)


def fetch(url):
    return subprocess.check_output(
        ["curl", "-fsSL", "--retry", "2", "--max-time", "60", url]
    )


tree = json.loads(
    fetch(
        f"https://api.github.com/repos/linouk23/NBA-Player-Movements/git/trees/{TREE}?recursive=1"
    )
)
if tree["sha"] != TREE or tree["truncated"]:
    raise ValueError("Unexpected inventory")
for item in tree["tree"]:
    path = item["path"]
    if "GSW" not in path or not path.endswith(".7z"):
        continue
    dest = root / Path(path).name
    raw = (
        dest.read_bytes()
        if dest.exists()
        else fetch(
            "https://raw.githubusercontent.com/linouk23/NBA-Player-Movements/master/"
            + quote(path)
        )
    )
    blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if blob != item["sha"]:
        raise ValueError(f"Archive differs from inventory: {path}")
    if not dest.exists():
        with dest.open("xb") as out:
            out.write(raw)
    print(dest.name, hashlib.sha256(raw).hexdigest(), flush=True)

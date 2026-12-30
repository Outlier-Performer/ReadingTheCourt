"""Run from project root with .venv/bin/python film_room.py."""

from pathlib import Path
import sys
from http.server import ThreadingHTTPServer

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from readingthecourt.viewer import Handler

if __name__ == "__main__":
    print("Open http://127.0.0.1:8733/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8733), Handler).serve_forever()

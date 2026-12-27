from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import pagerank, shortest_path

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="graph-pulse", description="Pure-Python graph PageRank & shortest-path CLI.")
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("pagerank"); pr.add_argument("edges_json")
    sp = sub.add_parser("path"); sp.add_argument("edges_json"); sp.add_argument("src"); sp.add_argument("dst")
    args = p.parse_args(argv)
    raw = json.loads(Path(args.edges_json).read_text(encoding="utf-8"))
    edges = [(e["src"], e["dst"], float(e.get("weight", 1.0))) for e in raw]
    if args.cmd == "pagerank":
        print(json.dumps(pagerank(edges), indent=2))
    else:
        print(json.dumps(shortest_path(edges, args.src, args.dst), indent=2))
    return 0

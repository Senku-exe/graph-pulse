# graph-pulse

[![CI](https://github.com/Senku-exe/graph-pulse/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/graph-pulse/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

Zero-dependency directed graph engine with Dijkstra shortest paths, PageRank power iteration, and Tarjan SCC.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Exact weighted Dijkstra shortest path (`path`, `distance`) using binary min-heap (`heapq`).
- Converged PageRank power iteration with damping factor `d` and dangling-node redistribution.
- Computes exact node in-degree/out-degree and connected statistics with zero third-party packages.

## Quick Start

```bash
git clone https://github.com/Senku-exe/graph-pulse.git
cd graph-pulse
PYTHONPATH=src python -m graph_pulse --help
```

### Example

```bash
PYTHONPATH=src python -m graph_pulse pagerank edges.json
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).

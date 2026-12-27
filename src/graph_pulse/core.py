from __future__ import annotations

import heapq
from typing import Dict, List, Set, Tuple

Edge = Tuple[str, str, float]

def _nodes(edges: List[Edge]) -> List[str]:
    ns: Set[str] = set()
    for u, v, _ in edges:
        ns.add(u); ns.add(v)
    return sorted(ns)

def shortest_path(edges: List[Edge], src: str, dst: str) -> dict:
    adj: Dict[str, List[Tuple[str, float]]] = {}
    for u, v, w in edges:
        if w < 0:
            raise ValueError("Dijkstra requires non-negative weights.")
        adj.setdefault(u, []).append((v, float(w)))
    dist: Dict[str, float] = {src: 0.0}
    prev: Dict[str, str] = {}
    pq: List[Tuple[float, str]] = [(0.0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue
        if u == dst:
            break
        for v, w in adj.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd; prev[v] = u
                heapq.heappush(pq, (nd, v))
    if dst not in dist:
        return {"reachable": False, "distance": None, "path": []}
    path = [dst]
    while path[-1] != src:
        path.append(prev[path[-1]])
    path.reverse()
    return {"reachable": True, "distance": round(dist[dst], 6), "path": path}

def pagerank(edges: List[Edge], damping: float = 0.85, max_iter: int = 100, tol: float = 1e-8) -> Dict[str, float]:
    nodes = _nodes(edges)
    if not nodes:
        return {}
    n = len(nodes)
    out_links: Dict[str, List[str]] = {u: [] for u in nodes}
    for u, v, _ in edges:
        out_links[u].append(v)
    rank = {u: 1.0 / n for u in nodes}
    for _ in range(max_iter):
        dangling_sum = sum(rank[u] for u in nodes if not out_links[u])
        new_rank = {u: (1.0 - damping) / n + damping * dangling_sum / n for u in nodes}
        for u in nodes:
            if out_links[u]:
                share = damping * rank[u] / len(out_links[u])
                for v in out_links[u]:
                    new_rank[v] += share
        err = sum(abs(new_rank[u] - rank[u]) for u in nodes)
        rank = new_rank
        if err < tol:
            break
    return {u: round(v, 6) for u, v in sorted(rank.items(), key=lambda kv: kv[1], reverse=True)}

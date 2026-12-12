from collections import defaultdict, deque
import math
from pathlib import Path


def load_graph(input_path: Path) -> dict[int, set[int]]:
    adj: dict[int, set[int]] = defaultdict(set)
    for line in input_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        node_str, neighbors_str = line.split("-")
        u = int(node_str)
        for v_str in neighbors_str.split(","):
            v = int(v_str)
            adj[u].add(v)
            adj[v].add(u)  # wires connect both ways
    return adj

def bfs_distances(adj: dict[int, set[int]], start: int) -> dict[int, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        curr = queue.popleft()
        for nxt in adj[curr]:
            if nxt not in dist:
                dist[nxt] = dist[curr] + 1
                queue.append(nxt)
    return dist

def find_middle_light(adj: dict[int, set[int]]) -> int:
    side = math.isqrt(len(adj))
    target_distance = side - 1
    corners = [node for node, neighbours in adj.items() if len(neighbours) == 2]

    distance_maps = [bfs_distances(adj, corner) for corner in corners]
    for node in adj:
        if all(d.get(node) == target_distance for d in distance_maps):
            return node
    raise ValueError("Middle light not found")

if __name__ == "__main__":
    input_path = Path(__file__).resolve().parent / "input.txt"
    adj = load_graph(input_path)
    print("Total lights:", len(adj), "Grid size:", math.isqrt(len(adj)))
    print("Middle light:", find_middle_light(adj))

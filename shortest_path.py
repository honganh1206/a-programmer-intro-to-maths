def bellman_ford(num_nodes, edges, source):
    dist = [float("inf")] * num_nodes
    dist[source] = 0

    # Repeat V-1 times: relax every edge
    # O(m x n)
    for _ in range(num_nodes - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    return dist

edges = [
    (0, 1, 4),
    (0, 2, 5),
    (1, 2, -3),   # negative edge
    (2, 3, 2),
    (1, 3, 6),
]

print(bellman_ford(4, edges, source=0))
# [0, 4, 1, 3]

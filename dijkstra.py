r"""
dijkstra(G(V, E), s):
    for v in V:
        d[v] <- INF
        prev[v] <- UNDEFINED
        add v to Q
    d[s] = 0
    T = V \ {s}

    while T not empty:
        u <- v in T that min(d[u])
        T.remove(u)
        S.add(u) # Mark visited and permanent?
        for e in E:
            alt <- d[u] + dist(u, v)
            if alt < d[v]:
                d[v] <- alt
                prev[v] <- u
    return d, prev
"""
import math

def dijkstra(G, s):
    d = {node: math.inf for node in G}
    prev = {node: None for node in G} # Tracing
    d[s] = 0
    T = set()
    while len(T) < len(G):
        # Find next vertex with smallest dist
        current = None
        smallest = math.inf
        for v in G:
            if v not in T and d[v] < smallest:
                smallest = d[v]
                current = v
        if current is None:
            # No vertex
            break
        T.add(current)
        # Update dists of neighbors
        for neighbor, length in G[current].items():
            if neighbor not in T and d[current] + length < d[neighbor]:
                d[neighbor] = d[current] + length
                prev[neighbor] = current
    return d, prev

graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'C': 5, 'D': 10},
    'C': {'E': 3},
    'D': {'F': 11},
    'E': {'D': 4},
    'F': {},
}

print(dijkstra(graph, 'A'))

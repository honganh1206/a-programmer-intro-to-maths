r"""
bfs(s):
    visited[s] <- 1; # Visited
    init(Q)
    enqueue(Q, s)
    while Q != null:
        dequeue(Q, u) # u is next vertex to be processed
        for v in adj[u]:
            if visited[v] == 0:
                visited[v] <- 1
                enqueue(Q, v)

main():
    for s in V: # Init
        visited[s] <- 0
    for s in V:
        if visited[s] == 0:
            bfs(s)
"""

from collections import deque

def bfs(s, adj, visited, before):
    visited[s] = 1 # Mark as visited
    before[s] = None
    Q = deque([s]) # Init queue and also enqueue s
    while Q:
        u = Q.popleft() # Next vertex to be processed in the queue, in 1st iteration u is s
        for v in adj[u]:
            if visited[v] == 0:
                visited[v] = 1
                before[v] = u
                Q.append(v)

V = [0, 1, 2, 3, 4]
adj = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1],
    3: [4],
    4: [3],
}

s, t = 0, 2

visited = {v: 0 for v in V}
before = {v: None for v in V} # Check if there is a path to vertex

bfs(s, adj, visited, before)
print(before)

if visited[t] == 0:
    print("No path")
else:
    path = [] # Check if there is a path to a specific vertex
    v = t
    while v is not None:
        path.append(v)
        v = before[v]
    print(path[::-1])

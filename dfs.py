r"""
dfs(s):
    visited[s] <- true
    for each v in adj[s]:
        if (visited[v] == false):
            dfs(v)
"""

def dfs(u, adj, visited, before):
    visited[u] = 1
    for v in adj[u]:
        if visited[v] == 0:
            before[v] = u
            dfs(v, adj, visited, before)

V = [0, 1, 2, 3, 4]
adj = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1],
    3: [4],
    4: [3],
}

visited = {s: 0 for s in V}  # init: every vertex unvisited
before = {} # Check for path before proceed
cnt = 0 # Check connectedness
for s in V:
    if visited[s] == 0:
        dfs(s, adj, visited, before) # each call explores one connected component
        cnt += 1 # One per component

print(cnt, before)

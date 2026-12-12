r"""
kruskal():
    # Sap xep m canh e_1 -> e_m co do dai (w) tang dan O(m x logm)
    T = {}
    for i < m: # O(m)
        if (T U {e_i} khong co chu trinh): # Kiem tra voi DFS() O(m + n)
            T = T U {e_1}

=> O(mlogm + m(m+n))
"""
from collections import defaultdict

def kruskal(edges):
    # Sorted by incrementing weight
    edges = sorted(edges)
    T = []
    adj = defaultdict(list)

    # Check for no cycle
    def has_path(adj, u, v):
        stack = [u]
        visited = {u}
        while stack:
            x = stack.pop()
            if x == v:
                # We reach the destination
                return True
            for y in adj[x]:
                if y not in visited:
                    visited.add(y)
                    stack.append(y)
        return False

    for w, u, v in edges:
        if not has_path(adj, u, v):
            T.append((w, u, v))
            adj[u].append(v)
            adj[v].append(u)

    return T

if __name__ == "__main__":
    dinh = ["A", "B", "C", "D"]
    canh = [
        (1, "A", "B"),
        (2, "B", "C"),
        (3, "A", "C"),
        (4, "C", "D"),
        (5, "B", "D"),
    ]

    T = kruskal(canh)
    print("CKNN:", T)
    print("Total weight:", sum(w for w, _, _ in T))

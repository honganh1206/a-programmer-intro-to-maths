r"""try(k):
    for a_k belong_to A_k (all cities):
        if a_k belong_to S_k (unvisited cities):
            x_k <- a_k (mark a_k as visited)
            f_k <- f_{k-1} + c[x_{k-1}][x_k] (mark visiting cost)
            if k == n:
                f_tour <- f_k + c[x_n][1] (return to 1st city)
                if f_tour < f*:
                    f* <- f_tour
                    x* <- x
                else if g(x_1, ..., x_k) < f*:
                    try(k+1)
                unmark a_k
                restore f_k

# Decide whether to go lower or not
g(x_1, ..., x_k): (lower bound)
    R <- {1, ..., n} \ {x_1, ..., x_k} # Unvisited cities
    lb <- f_k
    for i belong_to (R U {x_k}): # 
        lb = lb + min{ c[i][j] : j belong_to (R U {1}), j != i)} # Include path to return to starting point
    return lb

bnb():
    f* <- +infi
    x_1 <- 1 # Mark 1st city
    try(2)
    if f* < +infi:
        print f*, x*
    else:
        No solution
"""
def tps_bnb(c):
    n = len(c)
    if n == 1:
        return 0, [1]
    INF = float("inf")
    x = [0] * n
    visited = [False] * n
    f_star = INF # Best value
    x_star = None # Best route

    # Represent value of next branch
    def g(k, f_k):
        R = [i for i in range(n) if not visited[i]]
        lb = f_k
        for i in R + [x[k]]: # We count the edge moving away from x_k
            # Calculate the min value when moving away from point i
            lb += min(c[i][j] for j in R + [0] if j != i)   
        return lb

    def bt_bnb(k, f_k):
        nonlocal f_star, x_star
        for a in range(n):
            if not visited[a]:
                x[k] = a
                visited[a] = True
                f = f_k + c[x[k-1]][a] # Edge x_{k-1} to x_k
                if k == n - 1:
                    total = f + c[a][0] # Return to 1st city
                    if total < f_star:
                        f_star, x_star = total, x[:]
                elif g(k, f) < f_star:
                    bt_bnb(k+1, f)
                visited[a] = False # Reset to be used with next combination

    x[0] = 0
    visited[0] = True
    bt_bnb(1, 0)
    if f_star < INF:
        return f_star, [i + 1 for i in x_star]
    return None, None


C = [[0, 2, 9, 10], [2, 0, 6, 4], [9, 6, 0, 8], [10, 4, 8, 0]]
print(tps_bnb(C))

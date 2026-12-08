def permutations(nums):
    result = []
    def backtrack(path, remaining):
        if not remaining:
            # Every number is placed, complete solution
            result.append(path[:])
            return
        for i, x in enumerate(remaining):
            path.append(x) # Choose the solution index k
            backtrack(path, remaining[:i] + remaining[i+1:]) # Explore
            path.pop() # Undo the most recent choice (Sk = null)
    backtrack([], nums)
    return result

# print(permutations([1,2,3]))

def knapsack_bt(weights, values, cap):
    n = len(weights)
    bk = cap
    fk = 0 # Current value
    fopt = 0 # Best value
    x = [0] * n # Current solution
    xopt = [0] * n # Best solution

    def bt(k):
        nonlocal bk, fk, fopt, xopt
        # Build candidate Sk
        if bk >= weights[k]:
            t = 1 # Choice (to bring with)
        else:
            t = 0
        for j in range(t, -1, -1):
            # 1: Apply (save current state)
            x[k] = j
            bk = bk - weights[k] * x[k]
            fk = fk + values[k] * x[k]
            # 2: Recurse (go deeper)
            if k == n - 1:
                # Record complete solution
                if fk > fopt:
                    fopt  = fk
                    xopt = x.copy()
            else:
                # Items remain
                bt(k + 1)
            # 3: Undo: Restore state to before Apply, ready for next combination
            bk = bk + weights[k] * x[k]
            fk = fk - values[k] * x[k]

    bt(0)
    return fopt, xopt


weights = [4, 6, 3, 4, 2]
values = [10, 15, 6, 8, 4]
capacity = 12
print(knapsack_bt(weights, values, capacity))

import random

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
    calls = 0

    def bt(k):
        nonlocal bk, fk, fopt, xopt, calls
        calls += 1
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
    return fopt, xopt, calls


# weights = [4, 6, 3, 4, 2]
# values = [10, 15, 6, 8, 4]
# capacity = 12
# print(knapsack_bt(weights, values, capacity))

def knapsack_bnb(weights, values, cap):
    n = len(weights)
    bk = cap
    fk = 0 # Current value
    fopt = 0 # Best value
    x = [0] * n # Current solution
    xopt = [0] * n # Best solution
    calls = 0

    def bt(k):
        nonlocal bk, fk, fopt, xopt, calls
        calls += 1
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
                # Upper bound: Current value + Sum of remaining items
                # Reduce the number of branches we need to visit
                g = fk + sum(values[k + 1:])
                if g > fopt:
                    bt(k + 1)
            # 3: Undo: Restore state to before Apply, ready for next combination
            bk = bk + weights[k] * x[k]
            fk = fk - values[k] * x[k]

    bt(0)
    return fopt, xopt, calls

# weights = [4, 6, 3, 4, 2]
# values = [10, 15, 6, 8, 4]
# capacity = 12
# print(knapsack_bnb(weights, values, capacity))

random.seed(1)
print(f"{'n':>3} {'OPT':>6} {'knapsack_bt':>12} {'knapsack_bnb':>13} {'ratio':>8}")
for n in (5, 10, 15, 18, 20, 22):
    w = [random.randint(1, 50) for _ in range(n)]
    v = [random.randint(1, 50) for _ in range(n)]
    cap = sum(w) // 2
    f1, x1, c1 = knapsack_bt(w, v, cap)
    f2, x2, c2 = knapsack_bnb(w, v, cap)
    assert f1 == f2
    print(f"{n:>3} {f1:>6} {c1:>12} {c2:>13} {c2 / c1:>8.2%}")

def next_combination(a, m, n):
    i = m
    # Scan right to left so rightmost value is at max or not
    while i > 0 and a[i] == n - m + i:
        i -= 1

    if i == 0:
        return False

    # When a slot increments by 1, 
    # everything to its right reset to their smallest consecutive numbers
    a[i] += 1
    for j in range(i + 1, m + 1):
        a[j] = a[i] + j - i

    return True

n, m = 5, 3
# Index 0 is a dummy placeholder (0); active elements are at indexes 1..m
a = [0, 1, 2, 3] 

print(a[1:])  # Initial: [1, 2, 3]
while next_combination(a, m, n):
    print(a[1:])


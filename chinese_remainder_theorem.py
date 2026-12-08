from math import prod

def crt(remainders, moduli):
    M = prod(moduli)
    x = 0
    # Pair remainders and moduli as tuples in an array
    for ai, mi in zip(remainders, moduli):
        Mi = M // mi
        ui = pow(Mi, -1, mi) # Modular inverse
        x += ai * Mi * ui
    return x & M

print(crt([2, 3, 2], [3, 5, 7]))   # 23
print(crt([2, 3, 1], [3, 5, 7]))   # 8

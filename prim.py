r"""
# Giai bang ma tran O(n^2)
prim(G, C): # Do thi va ma tran bieu dien trong so cua do thi
    // Chon dinh tuy y r in V
    // Khoi tao T = (V(T), E(T)) voi V(T) = {r} va E(T) = {}
    while V(T) < n: # So dinh
        (u, v) la canh nhe nhat voi u in V(T) va v in (V(G) - V(T)) # Lat cat?
        E(T) <- E(T) U {(u, v)}
        V(T) <- V(T) U { v }
"""
INF = float("inf")

def prim_slide(A, r=0):
    # A[i][j] = INF nếu không có cạnh (i, j)
    n = len(A)
    V_T = {r}
    E_T = []

    d = [A[r][v] for v in range(n)] # d[v] = A(r, v) khoảng cách từ v đến tập đỉnh V(T)
    near = [r] * n # Dinh trong T ma v noi toi (Cây khung gần r nhất)
    d[r] = 0

    for _ in range(2, n + 1):
        # Start at 2 because r is in T
        v = -1
        for x in range(n):
            if x not in V_T:
                if v == -1 or d[x] < d[v]:
                    # x is better so take it
                    v = x
        if d[v] == INF:
            raise ValueError("Đồ thị không liên thông, không có cây khung")

        # Better choice so add?
        V_T.add(v)
        E_T.append((v, near[v], d[v])) # E(T) = E(T) ∪ {(v, near[v])}

        for u in range(n):
            if u not in V_T and d[u] > A[v][u]:
                d[u] = A[v][u]
                near[u] = v

    total = sum(w for _, _, w in E_T)
    return E_T, total

    
if __name__ == "__main__":
    # Đỉnh: 0=A, 1=B, 2=C, 3=D
    # AB=1, BC=2, AC=3, CD=4, BD=5
    C = [
        [0,   1,   3,   INF],   # A
        [1,   0,   2,   5],     # B
        [3,   2,   0,   4],     # C
        [INF, 5,   4,   0],     # D
    ]
    ten = ["A", "B", "C", "D"]

    E_T, tong = prim_slide(C, r=0)
    for v, u, w in E_T:
        print(f"{ten[u]}-{ten[v]} (weight: {w})")
    print("Total weight:", tong)


r"""
# Giải bằng heap
PRIM(G, gốc):
    trong_cay = {gốc}
    hàng_đợi = các cạnh đi từ gốc, ưu tiên theo trọng số
    while hàng_đợi không rỗng and |trong_cay| < n:
        lấy cạnh (w, u, v) nhẹ nhất trong hàng_đợi
        if v đã nằm trong trong_cay: bỏ qua
        else:
            thêm v vào trong_cay, thêm (u, v) vào T
            đưa các cạnh đi từ v vào hàng_đợi
    return T
"""

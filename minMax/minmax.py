import threading
def min_max_pool(submatrix, min_pools, max_pools, lock):
    min_val = min(min(row) for row in submatrix)
    max_val = max(max(row) for row in submatrix)
    with lock:
        min_pools.append(min_val)
        max_pools.append(max_val)
def divide_matrix(matrix):
    hor_cuts = [matrix[:2], matrix[2:]]
    ver_cuts = [[row[:2] for row in matrix], [row[2:] for row in matrix]]
    return hor_cuts, ver_cuts
def pool_2x2(min_pools, max_pools):
    min_matrix = [
    [min_pools[0], min_pools[1]],
    [min_pools[2], min_pools[3]]
    ]
    max_matrix = [
    [max_pools[0], max_pools[1]],
    [max_pools[2], max_pools[3]]
    ]
    return min_matrix, max_matrix

matrix = [
[1, 2, 3, 4],
[5, 6, 7, 8],
[9, 10, 11, 12],
[13, 14, 15, 16],
]
hor_cuts, ver_cuts = divide_matrix(matrix)
min_pools = []
max_pools = []
lock = threading.Lock()
min_thread1 = threading.Thread(target=min_max_pool, args=(hor_cuts[0],
min_pools, max_pools, lock))
max_thread1 = threading.Thread(target=min_max_pool, args=(hor_cuts[0],
min_pools, max_pools, lock))
min_thread2 = threading.Thread(target=min_max_pool, args=(hor_cuts[1],
min_pools, max_pools, lock))
max_thread2 = threading.Thread(target=min_max_pool, args=(hor_cuts[1],
min_pools, max_pools, lock))
min_thread1.start()
max_thread1.start()
min_thread2.start()
max_thread2.start()
min_thread1.join()
max_thread1.join()
min_thread2.join()
max_thread2.join()
min_matrix, max_matrix = pool_2x2(min_pools, max_pools)
print("Min Pool 2x2 Matrix:")
for row in min_matrix:
    print(row)
print("\nMax Pool 2x2 Matrix:")
for row in max_matrix:
    print(row)



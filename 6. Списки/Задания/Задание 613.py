def print_matrix(matrix):
    for row in matrix:
        for d in row:
            print(f"{d:3d}", end="")
        print()


n = int(input())

arr = [[1 if (i < j) and (i + j < n - 1) else 4 if (i > j) and (i + j < n - 1) else 2 if (i < j) and (
            i + j > n - 1) else 3 if (i > j) and (i + j > n - 1) else 0 for j in range(n)] for i in range(n)]
print_matrix(arr)

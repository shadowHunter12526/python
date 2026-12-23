def print_matrix(matrix):
    for row in matrix:
        for d in row:
            print(f"{d:3d}", end="")
        print()


n = int(input())

arr = [[(i == j) or (i + j == n - 1) for j in range(n)] for i in range(n)]
print_matrix(arr)

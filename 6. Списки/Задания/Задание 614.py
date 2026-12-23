def print_matrix(matrix):
    for row in matrix:
        for d in row:
            print(f"{d:3d}", end="")
        print()
n = int(input())
m = int(input())
arr = [[ 0 if (i == 0 or i == n-1) or (j == 0 or j == m-1) else 1 if (i == 1 or i == n-2) or (j == 1 or j == m-2) else 2 for j in range(m)] for i in range(n)]
print_matrix(arr)


def print_matrix(matrix):
    for row in matrix:
        for d in row:
            print(f"{d:3d}", end="")
        print()
n = int(input())
m = int(input())
a = 0
arr = [[ min(i, j, m-j, n-i) for j in range(m)] for i in range(n)]
print_matrix(arr)
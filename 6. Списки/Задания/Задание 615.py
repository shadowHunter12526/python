def print_matrix(matrix):
    for row in matrix:
        for d in row:
            print(f"{d:3d}", end="")
        print()
n = int(input())
m = int(input())
arr =  [list(map(int, input().split())) for i in range(n)]
for i in range(n):
    for j in range(m):
        arr[i][j] = arr[j][i]
print_matrix(arr)
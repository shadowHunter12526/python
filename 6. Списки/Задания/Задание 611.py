def print_matrix(matrix):
    for row in matrix:
        for d in row:
            print(f"{d:3d}", end="")
        print()


n = int(input())
m = int(input())

arr = [[(i + j + 1) % 2 for j in range(m)] for i in range(n)]
print_matrix(arr)

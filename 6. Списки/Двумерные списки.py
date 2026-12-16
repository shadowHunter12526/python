def print_matrix(matrix):
    for row in matrix:
        for d in row:
            print(f"{d:3d}", end="")
        print()
print_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
n =5
matrix = [[0]*n for i in range(n)]

edges = [(0,1), (1,2)]

for (i,j) in edges:
    matrix[i][j] = 1

for row in matrix:
    print(row)
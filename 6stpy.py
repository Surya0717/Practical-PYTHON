n=4

matrix=[[0]*n for i in range(n)]

edge={(1,2),(2,3)}

for (i,j) in edge:
    matrix[i][j]=1

for row in matrix:
    print(row)
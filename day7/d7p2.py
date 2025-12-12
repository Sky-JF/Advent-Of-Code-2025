def solution(file_name):
  cols = 0
  rows = 0
  with open(file_name) as file:
    for line in file:
      if cols == 0:
        cols = len(line) - 1#ignore \n
      rows += 1

  mat = [0] * (rows)
  for row in range(rows):
    mat[row] = ['.'] * cols

  with open(file_name) as file:
    i = 0
    for line in file:
      for j in range(cols):
        mat[i][j] = line[j]
      i += 1
  
  ans = 0
  for row in range(rows):
    for col in range(cols):
      if row + 1 < rows:
        if mat[row][col] == 'S':
          mat[row+1][col] = '|'
          times = [0] * cols
          times[col] = 1
        elif mat[row+1][col] == '.' and mat[row][col] == '|':
          mat[row+1][col] = '|'
        elif mat[row+1][col] == '^' and mat[row][col] == '|':
          if col - 1 >= 0:
            mat[row+1][col-1] = '|'
            times[col-1] += times[col]
          if col + 1 < cols:
            mat[row+1][col+1] = '|'
            times[col+1] += times[col]
          times[col] = 0
  ans = sum(times)
  #printMat(mat)
  print(ans)

def printMat(mat):
  for row in range(len(mat)):
    for col in range(len(mat[row])):
      print(mat[row][col], end='')
    print()

solution('./d7ex.txt')
solution('./d7input.txt')
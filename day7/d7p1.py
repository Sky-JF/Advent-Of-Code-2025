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
        elif mat[row+1][col] == '.' and mat[row][col] == '|':
          mat[row+1][col] = '|'
        elif mat[row+1][col] == '^' and mat[row][col] == '|':
          add = False
          if col - 1 >= 0:
            mat[row+1][col-1] = '|'
            add = True
          if col + 1 < cols:
            mat[row+1][col+1] = '|'
            add = True
          if add:
            ans += 1
  #print(mat)
  print(ans)


solution('./d7ex.txt')
solution('./d7input.txt')
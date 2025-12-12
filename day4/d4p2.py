def solution(file_name):
  rows = 0
  cols = 0
  with open(file_name) as file:
    for line in file:
      rows += 1
  with open(file_name) as file:
    for line in file:
      for ch in range(len(line)):
        cols += 1
      cols -= 1 #ignore \n
      break
  
  mat = ['.'] * rows
  for row in range(rows):
    mat[row] = ['.'] * cols
  with open(file_name) as file:
    row = 0
    for line in file:
      for col in range(cols):
        mat[row][col] = line[col]
      row += 1

  ans = 0
  while True:
    newAns = 0
    newMat = mat.copy()
    for row in range(rows):
      for col in range(cols):
        if mat[row][col] == '@' and not degreeGreaterThan4(mat, row, col, rows, cols):
          newAns += 1
          newMat[row][col] = '.'
    mat = newMat
    ans += newAns
    if (newAns == 0):
      break
  print(ans)


def degreeGreaterThan4(mat, row, col, rows, cols):
  deg = 0
  for i in range(row-1, row+2):
    for j in range(col-1, col+2):
      if not (i == row and j == col) and i >= 0 and j >= 0 and i < rows and j < cols and mat[i][j] == '@' :
        deg += 1
  if (deg >= 4):
    return True
  else:
    #print(f"{row}     {col}")
    return False
  
solution('./d4ex.txt')
solution('./d4input.txt')
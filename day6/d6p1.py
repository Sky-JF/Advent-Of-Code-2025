def solution(file_name):
  cols = 0
  rows = 0
  with open(file_name) as file:
    for line in file:
      rows += 1
  with open(file_name) as file:
    for line in file:
      nums = " ".join(line.split())
      nums = nums.split(" ")
      cols = len(nums)
      break

  mat = [0] * (rows - 1)
  for row in range(rows-1):
    mat[row] = [0] * cols
  ops = ['+'] * cols

  row = 0
  with open(file_name) as file:
    nums = []
    for line in file:
      nums = " ".join(line.split())
      nums = nums.split(" ")

      for i in range(cols):
        if row < rows - 1:
          mat[row][i] = int(nums[i])
        else:
          ops[i] = nums[i]
      
      row += 1

  ans = 0
  for col in range(cols):
    if ops[col] == '*':
      curr = 1
    else:
      curr = 0
    for row in range(rows - 1):
      if ops[col] == '*':
        curr *= mat[row][col]
      else:
        curr += mat[row][col]
    ans += curr
  print(ans)

solution('./d6input.txt')
solution('./d6ex.txt')


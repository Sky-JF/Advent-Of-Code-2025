def solution(file_name):
  cols = 0
  rows = 0
  with open(file_name) as file:
    for line in file:
      rows += 1
  with open(file_name) as file:
    for line in file:
      cols = len(line) - 1 #exclude \n
      break
  lines = [""] * rows
  with open(file_name) as file:
    i = 0
    for line in file:
      lines[i] = line
      i += 1
  
  nums = []
  ans = 0
  for ch in reversed(range(cols)):
    i = 0
    num = 0
    power = rows - 2 # 10^n where n is rows-2
    for line in lines:
      if i < rows - 1:
        if line[ch] != ' ':
          num += int(line[ch]) * 10**power
        else:
          num //= 10
        power -= 1
        i += 1
      else:
        nums.append(num)
        if line[ch] == '+':
          #print(nums)
          sum = 0
          for n in nums:
            sum += n
          ans += sum
          #print(sum)
          nums = []
        elif line[ch] == '*':
          #print(nums)
          prod = 1
          for n in nums:
            if n == 0:
              continue
            prod *= n
          ans += prod
          #print(prod)
          nums = []
  print(ans)


solution('./d6input.txt')
solution('./d6ex.txt')




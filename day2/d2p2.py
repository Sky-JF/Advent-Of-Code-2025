from functools import reduce

# function from https://stackoverflow.com/questions/6800193/what-is-the-most-efficient-way-of-finding-all-the-factors-of-a-number-in-python
def factors(n):
    return set(reduce(
        list.__add__,
        ([i, n//i] for i in range(1, int(n**0.5) + 1) if n % i == 0)))

def solution(file_name):
  with open(file_name, 'r') as file:
    for line in file:
      ranges = line.split(',')
    
  for i in range(len(ranges)):
    range1 = ranges[i].split('-')
    ranges[i] = range1
    ranges[i][0] = ranges[i][0]
    ranges[i][1] = ranges[i][1]

  ans = 0
  for ran in ranges:
    if (len(ran[1]) == 1):
      continue

    curr = ran[0]
    num = int(curr)
    while num <= int(ran[1]):
      num = int(curr)
      if num >= int(ran[0]) and num <= int(ran[1]) and hasPattern(curr):
        ans += num
      curr = str(int(curr) + 1)
    
  print(ans)
  
def hasPattern(s):
  for l in factors(len(s)):
    if l == len(s):
      continue
    
    pt = s[0:l]
    pattern = True
    for i in range(1, len(s)//l):
      if pt != s[i*l:(i+1)*l]:
        pattern = False
    if (pattern):
      return True
    
  return False






solution('./d2input.txt') #10015448011
solution('./d2ex.txt')

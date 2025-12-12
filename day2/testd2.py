from functools import reduce

# function from https://stackoverflow.com/questions/6800193/what-is-the-most-efficient-way-of-finding-all-the-factors-of-a-number-in-python
def factors(n):
    return set(reduce(
        list.__add__,
        ([i, n//i] for i in range(1, int(n**0.5) + 1) if n % i == 0)))

def hasPattern(s):
  print(factors(len(s)))
  for l in factors(len(s)):
    if l == len(s):
      continue
    
    pt = s[0:l]
    if (l != 1):
      print(l)
    pattern = True
    for i in range(1, len(s)//l):
      print(f"{pt}      {s[i*l:(i+1)*l]}")
      if pt != s[i*l:(i+1)*l]:
        pattern = False
    if (pattern):
      return True
    
  return False
  
print(hasPattern('112112'))

s= '112234'
print(factors(len(s)))
for l in factors(len(s)):
  if l == len(s):
      continue
  print(l)
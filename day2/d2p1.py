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
    if len(ran[0]) % 2 != 0:
      ran[0] = str(10 ** len(ran[0]))
    if len(ran[1]) % 2 != 0:
      ran[1] = str(10 ** (len(ran[1]) - 1) - 1)
    if (int(ran[0]) > int(ran[1])):
      continue
    
    str1 = ran[0]
    curr = str1[0:len(str1)//2]
    num = int(curr+curr)
    while num <= int(ran[1]):
      num = int(curr+curr)
      if num >= int(ran[0]) and num <= int(ran[1]):
        ans += num
      curr = str(int(curr) + 1)
  
  print(ans)




solution('./d2input.txt') # 24747430309
                          # 30962646823
solution('./d2ex.txt')
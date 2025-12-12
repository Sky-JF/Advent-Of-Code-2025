import math

def solution(file_name):
  floor = []
  best = ((0,0),(0,0))
  bestDist = 0
  with open(file_name) as file: 
    for line in file:
      num = line.split(',')
      floor.append((int(num[0]), int(num[1])))
  for i in range(len(floor)):
    for j in range(len(floor)):
      if i == j:
        continue
      len1 = 1 + abs(floor[i][0] - floor[j][0])
      len2 = 1 + abs(floor[i][1] - floor[j][1])
      area = len1 * len2
      if area > bestDist:
        best = ((floor[i][0], floor[i][1]), (floor[j][0], floor[j][1]))
        bestDist = area
  area = (1 + abs(best[0][0] - best[1][0])) * (1 + abs(best[0][1] - best[1][1]))
  #print(best)
  print(area)

solution('./d9ex.txt')
solution('./d9input.txt') # 3403300850 too low
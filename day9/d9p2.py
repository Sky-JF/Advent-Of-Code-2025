import math
from collections import deque 

def solution(file_name):
  floor = []
  maxX = 0
  maxY = 0
  with open(file_name) as file: 
    for line in file:
      num = line.split(',')
      floor.append((int(num[0]), int(num[1])))
      if int(num[0]) > maxX:
        maxX = int(num[0])
      if int(num[1]) > maxY:
        maxY = int(num[1])
  maxY += 1
  maxX += 1

  mat = ['.'] * maxY
  for y in range(maxY):
    mat[y] = ['.'] * maxX
  
  first = floor[0]
  mat[floor[0][1]][floor[0][0]] = '#'
  lastInList = floor[len(floor)-1]
  last = first
  for i in range(1, len(floor)):
    x = floor[i][0] - last[0]
    y = floor[i][1] - last[1]
    if x == 0:
      start, end=  0, 0
      if floor[i][1] > last[1]:
        start = last[1]
        end = floor[i][1]
      else:
        start = floor[i][1]
        end = last[1]
      for yi in range(start, end):
        mat[yi][floor[i][0]] = 'X'
    elif y == 0:
      start, end=  0, 0
      if floor[i][0] > last[0]:
        start = last[0]
        end = floor[i][0]
      else:
        start = floor[i][0]
        end = last[0]
      for xi in range(start, end):
        mat[floor[i][1]][xi] = 'X'
    mat[floor[i][1]][floor[i][0]] = '#'
    mat[last[1]][last[0]] = '#'
    last = floor[i]

  x = lastInList[0] - first[0]
  y = lastInList[1] - first[1]
  if x == 0:
    start, end=  0, 0
    if lastInList[1] > first[1]:
      start = first[1]
      end = lastInList[1]
    else:
      start = lastInList[1]
      end = first[1]
    for yi in range(start, end):
      mat[yi][lastInList[0]] = 'X'
  elif y == 0:
    start, end=  0, 0
    if lastInList[0] > first[0]:
      start = first[0]
      end = lastInList[0]
    else:
      start = lastInList[0]
      end = first[0]
    for xi in range(start, end):
      mat[lastInList[1]][xi] = 'X'
  mat[lastInList[1]][lastInList[0]] = '#'
  mat[first[1]][first[0]] = '#'


  with open('output.txt', 'w') as file:
    for y in range(len(mat)):
      for x in range(len(mat[y])):
        file.write(mat[y][x])
      file.write('\n')
  return

  best = ((0,0),(0,0))
  bestDist = 0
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

def solution2(file_name):
  # first, get all red tiles and the locations that are lines (to right, left, below, top of red tiles)
  redOrder = []
  redTiles = {} #key: y value; value: set of x values
  xSort = []
  ySort = []
  with open(file_name) as file: 
    for line in file:
      num = line.split(',')
      x = int(num[0])
      y = int(num[1])
      redOrder.append((x, y))
      if y in redTiles:
        redTiles[y].add(x)
      else:
        redTiles[y] = set()
        redTiles[y].add(x)        
      xSort.append(x)
      ySort.append(y)
  xSort = list(set(xSort))
  xSort.sort()
  ySort = list(set(ySort))
  ySort.sort()

  # Create compressed grid coordinates
  curr = 0
  id = 0
  xNodes = {}
  for x in xSort:
    if x != curr:
      xNodes[id] = (curr, x-1) #range corresponding to this compressed set of nodes
      id += 1
    xNodes[id] = x
    id += 1
    curr = x + 1
  xNodes[id] = (curr, 100000)
  curr = 0
  id = 0
  yNodes = {}
  for y in ySort:
    if y != curr:
      yNodes[id]= (curr, y-1)
      id += 1
    yNodes[id] = y
    id += 1
    curr = y + 1
  yNodes[id] = (curr, 100000)

  # Assign id pairs to actual coordinate pairs
  redIdToCoord = {}
  redCoordToId = {}
  for x in xNodes:
    for y in yNodes:
      if type(()) != type(xNodes[x]) and type(()) != type(yNodes[y]) and \
        yNodes[y] in redTiles and xNodes[x] in redTiles[yNodes[y]]:
        redIdToCoord[(x, y)] = (xNodes[x], yNodes[y])
        redCoordToId[(xNodes[x], yNodes[y])] = (x, y)
  
  # get correct order of compressed coordinates (ids)
  redOrderIds = []
  for xy in redOrder:
    redOrderIds.append(redCoordToId[xy])

  # set grid to correct tile types (green, red, standard)
  grid = ['.'] * len(yNodes)
  for row in range(len(yNodes)):
    grid[row] = ['.'] * len(xNodes)

  lastRed = redOrderIds[len(redOrderIds) - 1]
  for xy in redOrderIds:
    grid[xy[1]][xy[0]] = '#'
    if xy[0] == lastRed[0]:
      if xy[1] > lastRed[1]:
        for yi in range(lastRed[1]+1, xy[1]):
          grid[yi][xy[0]] = 'X'
      else:
        for yi in range(xy[1]+1, lastRed[1]):
          grid[yi][xy[0]] = 'X'
    elif xy[1] == lastRed[1]:
      if xy[0] > lastRed[0]:
        for xi in range(lastRed[0]+1, xy[0]):
          grid[xy[1]][xi] = 'X'
      else:
        for xi in range(xy[0]+1, lastRed[0]):
          grid[xy[1]][xi] = 'X'
    else:
      print(f"{xy[0]}      {xy[1]}")
      print(f"{lastRed[0]}      {lastRed[1]}")
    lastRed = xy
    
  # Flood fill to fill in green tiles in middle
  greenTiles = deque()
  firstTile = redOrderIds[0]
  i, j = -1, 1 #-1, 1 for input; 1, 1 for example %%%
  done = False
  originalGrid = [row[:] for row in grid]
    
  while not done:
    try:
      greenTiles.append((firstTile[0]+i, firstTile[1]+j))
      while len(greenTiles) != 0:
        curr = greenTiles.pop()
        grid[curr[1]][curr[0]] = 'X'
        for x in range(curr[0]-1, curr[0]+2):
          for y in range(curr[1]-1, curr[1]+2):
            if grid[y][x] == '.':
              greenTiles.append((x, y))
      done = True
    except: #attempt each diagonal to find the correct one
      if i == 1 and j == 1:
        i = -1
      elif i == -1 and j == 1:
        j = -1
      elif i == -1 and j == -1:
        i = 1
      elif i == 1 and j == -1:
        j == 1
      grid = originalGrid

  # Find best two corners and check includes only green tiles
  bestPos = ((0,0), (0,0))
  bestIds = ((0,0), (0,0))
  bestArea = 0
  for xy1 in redOrderIds:
    for xy2 in redOrderIds:
      if xy1 == xy2:
        continue
      len1 = 1 + abs(xNodes[xy1[0]] - xNodes[xy2[0]])
      len2 = 1 + abs(yNodes[xy1[1]] - yNodes[xy2[1]])
      area = len1 * len2
      if area > bestArea and checkGreenTiles(xy1, xy2, grid):
        bestPos = ((xNodes[xy1[0]], yNodes[xy1[1]]), (xNodes[xy2[0]], yNodes[xy2[1]]))
        bestIds = ((xy1[0], xy1[1]), (xy2[0], xy2[1]))
        bestArea = area

  print(bestIds)
  print(bestPos)
  print(bestArea)
  #printGrid(grid)
  writeGridToFile(grid, file_name)

def checkGreenTiles(xy1, xy2, grid):
  startX, endX = 0, 0
  startY, endY = 0,0
  if xy1[0] > xy2[0]:
    startX = xy2[0]
    endX = xy1[0]
  else:
    startX = xy1[0]
    endX = xy2[0]
  if xy1[1] > xy2[1]:
    startY = xy2[1]
    endY = xy1[1]
  else:
    startY = xy1[1]
    endY = xy2[1]
  for x in range(startX, endX+1):
    for y in range(startY, endY+1):
      if grid[y][x] == '.':
        return False
  return True

def printGrid(grid):
  for y in range(len(grid)):
    for x in range(len(grid[y])):
      print(grid[y][x], end='')
    print()

def writeGridToFile(grid, file_name):
  name = file_name[2:6]
  with open(f"output-{name}.txt", 'w') as file:
    for y in range(len(grid)):
      for x in range(len(grid[y])):
        file.write(grid[y][x])
      file.write('\n')
  return


#solution2('./d9ex.txt')
solution2('./d9input.txt')
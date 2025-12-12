from collections import deque

def solution(file_name):
  edges = {}
  verts = set()
  with open(file_name)as file:
    for line in file:
      start = line[0:3]
      end = line[5:].removesuffix('\n').split(' ')
      verts.add(start)
      if start not in edges:
        edges[start] = set()
      for node in end:
        edges[start].add(node)
  
  next = deque()
  next.append('svr')
  found =  False #find whether fft or dac is first
  first = ''
  while not found:
    curr = next.pop()
    if curr == 'fft':
      first = 'fft'
      found = True
    elif curr == 'dac':
      first = 'dac'
      found = True
    elif curr != 'out':
      for node in edges[curr]:
        next.append(node)

  first = 'fft'
  if first == 'dac':
    second = 'fft'
  else:
    second = 'dac'

  p1 = pathTo('svr', first, edges)
  p2 = pathTo(first, second, edges)
  p3 = pathTo(second, 'out', edges)
  ans = p1*p2*p3
  print(f"{p1}    {p2}     {p3}")
  print(ans)
  print(cache)
  
  return
"""  next = deque()
  next.append(first)
  p2 = 0
  while len(next) > 0:
    curr = next.pop()
    if curr == second:
      p2 += 1
    elif curr != 'out':
      for node in edges[curr]:
        next.append(node)

  next = deque()
  next.append(second)
  p3 = 0
  while len(next) > 0:
    curr = next.pop()
    if curr == 'out':
      p3 += 1
    else:
      for node in edges[curr]:
        next.append(node)

  ans = p1*p2*p3
  print(ans)

  return

  currPath = (False, False) #seen fft, seen dac
  next.append(('svr', currPath))
  seenStates = set()
  seenStates.add(('svr', currPath))
  ans = 0
  while len(next) > 0:
    curr = next.pop()
    if curr[0] == 'out' and curr[1][0] and curr[1][1]:
      ans += 1
    elif curr[0] == 'out':
      continue
    else:
      for node in edges[curr[0]]:
        fft = curr[1][0]
        dac = curr[1][1]
        if node == 'fft':
          fft = True
        if node == 'dac':
          dac = True
        newPath = (fft, dac)
        if (node, newPath) not in seenStates:
          next.append((node, newPath))
  print(ans )"""

cache = {}
def pathTo(start, end, edges):
  if (start, end) in cache:
    return cache[(start, end)]

  paths = 0
  for node in edges[start]:
    if node == end:
      paths += 1
    elif node not in edges:
      continue
    else:
      paths += pathTo(node, end, edges)
  cache[(start, end)] = paths
  return paths

#solution('./d11ex2.txt')
solution('./d11input.txt')
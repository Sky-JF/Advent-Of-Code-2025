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
  next.append('you')
  ans = 0
  while len(next) > 0:
    curr = next.pop()
    if curr == 'out':
      ans += 1
    else:
      for node in edges[curr]:
        next.append(node)
  print(ans )


solution('./d11ex.txt')
solution('./d11input.txt')
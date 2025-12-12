import networkx as nx
import math
import heapq

def solution(file_name):
  G = nx.Graph()
  nodes = {}
  id = 0
  with open(file_name) as file:
    for line in file:
      coord = line.split(',')
      nodes[id] = (int(coord[0]), int(coord[1]), int(coord[2]))
      id += 1
  for node in nodes:
    G.add_node(node)
    for node2 in nodes:
      if node != node2:
        x2 = (nodes[node][0]-nodes[node2][0])*(nodes[node][0]-nodes[node2][0])
        y2 = (nodes[node][1]-nodes[node2][1])*(nodes[node][1]-nodes[node2][1])
        z2 = (nodes[node][2]-nodes[node2][2])*(nodes[node][2]-nodes[node2][2])
        G.add_edge(node, node2, weight=math.sqrt(x2+y2+z2))
  
  edges = list(G.edges(data=True))
  pq = []
  for edge in edges:
    heapq.heappush(pq, (edge[2]['weight'], (edge[0], edge[1])))

  H = nx.Graph()
  for node in nodes:
    H.add_node(node)
  for i in range(1000):
    edge = heapq.heappop(pq) # format is (weight, (node1, node2))
    H.add_edge(edge[1][0], edge[1][1], weight=edge[0])
  
  sizes = []
  subgraphSets = list(nx.connected_components(H))
  for set in subgraphSets:
    heapq.heappush(sizes, (-len(set),))
  prod= 1
  for i in range(3):
    prod *= -(heapq.heappop(sizes))[0]
  print(prod)


#solution('./d8ex.txt')
solution('./d8input.txt')
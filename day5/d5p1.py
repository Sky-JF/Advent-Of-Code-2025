def solution(ranges_file, ids_file):
  fresh = set()
  with open(ranges_file) as file:
    for line in file:
      ranges = line.split('-')
      for i in range(int(ranges[0]), int(ranges[1])+1):
        fresh.add(i)
  
  ans = 0
  with open(ids_file) as file: 
    for line in file:
      if int(line) in fresh:
        ans += 1
  print(ans)

def solution2(ranges_file, ids_file):
  freshRanges = []
  with open(ranges_file) as file:
    for line in file:
      ranges = line.split('-')
      freshRanges.append((int(ranges[0]), int(ranges[1])))

  ans = 0
  with open(ids_file) as file: 
    for line in file:
      for rangeT in freshRanges:
        if int(line) <= rangeT[1] and int(line) >= rangeT[0]:
          #print(line)
          ans += 1
          break
  print(ans)


solution2('./d5ranges.txt', './d5ids.txt')
solution2('./d5exran.txt', './d5exid.txt')
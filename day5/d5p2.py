from collections import deque

def solution2(ranges_file):
  ans = 0
  seenRanges = []
  addRanges = deque()
  with open(ranges_file) as file:
    for line in file:
      rangesTemp = line.split('-')
      addRanges.append((int(rangesTemp[0]), int(rangesTemp[1])))
  
  while len(addRanges) != 0:
    newRange = addRanges.pop()
    for rangeT in seenRanges:
      if rangeT[0] > newRange[1] or rangeT[1] < newRange[0]:
        continue
      elif rangeT[0] > newRange[0] and rangeT[1] < newRange[1]:
        temp = (newRange[0], rangeT[0]-1)
        if temp[0] <= temp[1]:
          addRanges.append(temp)
        newRange = (rangeT[1]+1, newRange[1]) #check this too for validity
      elif rangeT[0] <= newRange[0] and rangeT[1] < newRange[1]:
        newRange = (rangeT[1]+1, newRange[1])
      elif rangeT[0] > newRange[0] and rangeT[1] >= newRange[1]:
        newRange = (newRange[0], rangeT[0]-1)
      elif rangeT[0] <= newRange[0] and rangeT[1] >= newRange[1]:
        newRange = (1, -1) #no new values
        break
      
      #print(newRange)

    if newRange[0] <= newRange[1]:
      ans += 1+ newRange[1] - newRange[0]
      seenRanges.append(newRange)

  print(ans)


solution2('./d5ranges.txt') #351855613792312 too high
solution2('./d5exran.txt')
solution2('./d5ex2.txt')
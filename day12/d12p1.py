def solution(input, shapes_file):
  shapes = {}
  with open(shapes_file) as file:
    newShape = []
    id = 0
    lineNum = 0
    size = 0
    for line in file:
      firstChar = True
      for i in range(len(line)):
        if str.isnumeric(line[i]):
          id = int(line[i])
          lineNum = 0
        elif line[i] == '#' or line[i] == '.':
          if firstChar:
            newShape.append([])
            firstChar = False
          if line[i] == '#':
            size += 1
          newShape[lineNum].append(line[i])
      if line[0] == '#' or line[0] == '.':
        lineNum += 1
      elif line.strip('\n') == '':
        shapes[id] = (newShape, size)
        newShape = []
        size = 0
  
  ans = 0
  with open(input) as file:
    for line in file:
      length = 0
      for i in range(len(line)):
        if line[i] == ':':
          break
        length += 1
      dims = line[0:length].split('x')
      size = int(dims[0]) * int(dims[1])
      pres = line[length+1:] #presents
      freqs = pres.removeprefix(' ').removesuffix('\n').split(' ')
      space = 0
      i = 0
      for freq in freqs:
        space += int(freq) * shapes[i][1]
        i += 1
      if space <= size:
        ans += 1
  print(ans)






solution('./d12ex.txt', './d12shapesex.txt')
solution('./d12input.txt', './d12shapes.txt')
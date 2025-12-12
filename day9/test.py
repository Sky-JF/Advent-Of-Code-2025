def findRepeat(file_name):
  seen = set()
  with open(file_name) as file:
    for line in file:
      num = line.split(',')
      if (int(num[0]), int(num[1])) in seen:
        print(f"Seen {(int(num[0]), int(num[1]))}")
      else:
        seen.add((num[0], num[1]))
        #print("added")

findRepeat('./d9input.txt')
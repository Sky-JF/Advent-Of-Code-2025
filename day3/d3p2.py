def solution(file_path):
  size = 12
  with open(file_path) as file:
    ans = 0
    for line in file:
      pow = [(int(line[i]), i) for i in range(size)]
      for i in range(1, len(line)-1): #account for \n

        print("pow: ", end='')
        for j in range(size):
          print(pow[j][0], end='')
        print()

        jol = int(line[i])
        for j in range(size):
          if i ==6 and j ==3 and False:
            print(len(line))
            print(jol > pow[j][0], end='')
            print(size - j <= len(line) - i - 1, end='')
            print(i > pow[j][1])
          if jol > pow[j][0] and size - j <= len(line) - i - 1 and i > pow[j][1]:
            for k in range(size-j):
              pow[j+k] = (int(line[i+k]), i+k) 
            break
          
      '''
      print("pow-ans: ", end='')
      for i in range(size):
        print(pow[i][0], end='')
      print()
      for i in range(size):
        print(f" {pow[i][1]}", end='')
      print()
      '''
      for i in range(size):
        ans += pow[i][0] * (10**(size-i-1))
    print(ans)

solution('./d3ex.txt')
solution('./d3ex2.txt')
solution('./d3input.txt') #171281766350587 low


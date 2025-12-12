def solution(file_path):
  with open(file_path) as file:
    ans = 0
    for line in file:
      pow0 = int(line[0])
      pow1 = int(line[1])
      for i in range(1, len(line)-1): #account for \n
        jol = int(line[i])
        if jol > pow0 and i != len(line) - 2: #account for \n
          pow0 = jol
          pow1 = int(line[i+1])
        elif jol > pow1:
          pow1 = jol
      ans += pow0 * 10 + pow1
      #print(pow0*10+pow1)
    print(ans)

solution('./d3ex.txt')
solution('./d3ex2.txt')
solution('./d3input.txt')


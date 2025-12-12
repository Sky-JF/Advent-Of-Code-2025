def solution(file_path):
  curr =  50
  ans = 0
  last = curr
  with open(file_path, 'r') as file:
    for line in file:
      num = int(line[1:])
      if (line[0] == 'R'):
        curr += num
        ans += curr // 100
        curr = curr % 100
      else:
        curr -= num
        ans += abs(curr) // 100
        if (curr < 0):
          if last != 0:
            ans += 1
          t = abs(curr) // 100
          if (abs(curr) % 100 == 0):
            t -= 1
          curr = curr + 100 * (t+1)
        elif curr == 0:
          ans += 1
      last = curr
      print(f"ans: {ans}    curr: {curr}")
    
    



  return ans

print(solution("./p1Input.txt")) #above 6427
print(solution("./example.txt"))
print(solution("./example2.txt"))
import pulp as lp

def solution(file_name):
  goals = {} #key: id; val: list of goals
  buttonOps = {} #key: id; val: list of list of lights that change
  opsLightToButtons = {} #key: id; val: dict of light changed (key) to list (value) of number of button that can change that light
  id = 0

  with open(file_name) as file:
    for line in file:
      s1, e1 = 0,0
      s2, e2 = [],[]
      s3, e3 = 0,0
      for i in range(len(line)):
        if line[i] == '[':
          s1 = i
        elif line[i] == ']':
          e1 = i
        elif line[i] == '(':
          s2.append(i)
        elif line[i] == ')':
          e2.append(i)
        elif line[i] == '{':
          s3 = i
        elif line[i] == '}':
          e3 = i
      currGoal = []
      for i in range(s1+1, e1):
        if line[i] == '.':
          currGoal.append(False)
        else:
          currGoal.append(True)
      goals[id] = currGoal
      currOps = []
      for i in range(len(s2)):
        temp = line[s2[i]+1:e2[i]].split(',')
        op = []
        for val in temp:
          op.append(int(val))
        currOps.append(op)
      buttonOps[id] = currOps
      currLightToButton = {}
      for op in range(len(currOps)): #number of the operation
        for light in currOps[op]:
          if light not in currLightToButton:
            currLightToButton[light] = []
          currLightToButton[light].append(op)
      opsLightToButtons[id] = currLightToButton

      id += 1
  
  ans = 0
  for goalId in range(len(goals)):
    lpProb = lp.LpProblem("Goal", lp.LpMinimize)
    ids = [i for i in range(len(buttonOps[goalId]))]
    vars = []
    for id in ids:
      vars.append(lp.LpVariable(f"x{id}", 0, 1, cat='Binary'))
    k = []
    for kId in range(len(goals[goalId])):
      k.append(lp.LpVariable(f"k{kId}", lowBound=0, cat='Integer'))

    expr = 0
    for id in ids:
      expr += vars[id]
    lpProb += expr, "currGoalAnswer"

    for light in opsLightToButtons[goalId]:
      expr = 0
      for button in opsLightToButtons[goalId][light]:
        expr += vars[button]
      if goals[goalId][light]:
        lpProb += expr == 2 * k[light] + 1
      else:
        lpProb += expr == 2 * k[light]
    
    lpProb.solve()
    ans += int(lp.value(lpProb.objective))
  print(ans)




solution('./d10ex.txt')
solution('./d10input.txt')

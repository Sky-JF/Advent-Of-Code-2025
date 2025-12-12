import pulp

my_lp_prob = pulp.LpProblem("My problem", pulp.LpMinimize)
ids = [i for i in range(6)]
vars = []
for id in ids:
  vars.append(pulp.LpVariable(f"x{id}", 0, 1, cat='Binary'))
k = []
for i in range(4):
  k.append(pulp.LpVariable(f"k{i}", lowBound=0, cat='Integer'))

expr = 0
for id in ids:
  expr += vars[id]
my_lp_prob += expr, "Z"

my_lp_prob += vars[4] + vars[5] == 2 * k[0]
my_lp_prob += vars[1] + vars[5] == 2 * k[1] + 1
my_lp_prob += vars[2] + vars[3] + vars[4] == 2 * k[2] + 1
my_lp_prob += vars[0] + vars[1] + vars[3] == 2 * k[3]

my_lp_prob.solve()


for variable in my_lp_prob.variables():
  print("{} = {}".format(variable.name, variable.varValue))

print(pulp.value(my_lp_prob.objective))

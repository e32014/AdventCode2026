import re
import z3

file = open('input.txt')
solver = z3.Solver()
for line in file:
    if 'is at' in line.strip():
        found = re.match('([A-Z]+) is at (\d+),(\d+)', line.strip())
        solver.add((z3.Real(found.group(1)+"_x") == found.group(2)))
        solver.add((z3.Real(found.group(1)+"_y") == found.group(3)))
    elif 'is between' in line.strip():
        found = re.match('([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line.strip())
        solver.add(2 * z3.Real(found.group(1)+"_x") == z3.Real(found.group(2)+"_x") + z3.Real(found.group(3)+"_x") )
        solver.add(2 * z3.Real(found.group(1)+"_y") == z3.Real(found.group(2)+"_y") + z3.Real(found.group(3)+"_y") )
    else:
        found = re.match('([A-Z]+) is ([+\-\d]+),([+\-\d]+) from ([A-Z]+)', line.strip())
        solver.add(z3.Real(found.group(1)+"_x") == z3.Real(found.group(4)+"_x") + int(found.group(2)))
        solver.add(z3.Real(found.group(1)+"_y") == z3.Real(found.group(4)+"_y") + int(found.group(3)))

solver.check()
model = solver.model()
print(model[z3.Real('X_x')], model[z3.Real('X_y')], sep=',')
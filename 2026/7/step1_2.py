import sys
from z3 import Real, Solver, sat


def get_var(vars, name):
    if name not in vars:
        vars[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
    return vars[name]


def get_input_vals(instruction):
    if "from" in instruction:
        _, instruction = instruction.split(" from ")
        return (instruction,)
    if "between" in instruction:
        _, instruction = instruction.split(" between ")
        return instruction.split(" and ")
    return ()


def solve_z3(instructions, destination):
    s = Solver()
    vars = dict()

    for instruction in instructions:
        if " is at " in instruction:
            v, instruction = instruction.split(" is at ")
            x, y = instruction.split(",")
            v = get_var(vars, v)
            s.add(v[0] == int(x))
            s.add(v[1] == int(y))
            continue
        if " is between " in instruction:
            v, instruction = instruction.split(" is between ")
            v = get_var(vars, v)
            a, b = instruction.split(" and ")
            a = get_var(vars, a)
            b = get_var(vars, b)
            s.add(2 * v[0] == a[0] + b[0])
            s.add(2 * v[1] == a[1] + b[1])
            continue
        if " is " in instruction:
            v, instruction = instruction.split(" is ")
            v = get_var(vars, v)
            xy, a = instruction.split(" from ")
            a = get_var(vars, a)
            x, y = xy.split(",")
            s.add(v[0] == (a[0] + int(x)))
            s.add(v[1] == (a[1] + int(y)))

    if s.check() != sat:
        for item in s.unsat_core():
            print("  CORE:", item)
        print(s.check())
        return None
    m = s.model()
    x0 = m.eval(vars[destination][0], model_completion=True)
    x1 = m.eval(vars[destination][1], model_completion=True)
    return (x0.as_fraction(), x1.as_fraction())


def pr(x):
    return f"{x[0]},{x[1]}"


instructions = [l.strip() for l in sys.stdin.readlines()]
print("Step 1:", pr(solve_z3(instructions, "SHOVEL")))
print("Step 2:", pr(solve_z3(instructions, "X")))

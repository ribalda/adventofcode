import sys
from collections import deque


def apply_op(val, op):
    if op == "bksp":
        return val // 10
    if op == "oct":
        return int(oct(val)[2:])
    if op[0] == "/":
        return val // int(op[1:])
    if op[0] == "*":
        return val * int(op[1:])
    if "->" in op:
        a, b = op.split("->")
        return int(str(val).replace(a, b))
    return val * 10 + int(op)


def get_outputs(ops, max_steps):
    visited = {0}
    todo = deque([(0, 0)])
    while todo:
        val, step = todo.popleft()
        if max_steps > 0 and step >= max_steps:
            continue

        new_step = step + 1
        for o in ops:
            new_val = apply_op(val, o)
            if max_steps <= 0 and new_val > 9999:
                continue
            if new_val in visited:
                continue
            visited.add(new_val)
            todo.append((new_val, new_step))

    return visited


ops = tuple([x[1:-1] for x in sys.stdin.readline().strip().split()])
print("Step 1:", sum(get_outputs(ops, 3)))
print("Step 2:", sum(get_outputs(ops, -1)))

import sys


def get_input_vals(instruction):
    if "from" in instruction:
        _, instruction = instruction.split(" from ")
        return (instruction,)
    if "between" in instruction:
        _, instruction = instruction.split(" between ")
        return instruction.split(" and ")
    return ()


def process_instruction(instruction, pos):
    if " is at " in instruction:
        p, xy = instruction.split(" is at ")
        x, y = xy.split(",")
        pos[p] = (int(x), int(y))
        return
    if " from " in instruction:
        p, instruction = instruction.split(" is ")
        xy, i = instruction.split(" from ")
        x, y = xy.split(",")
        pos[p] = (pos[i][0] + int(x), pos[i][1] + int(y))
        return
    p, instruction = instruction.split(" is between ")
    i, j = instruction.split(" and ")
    pos[p] = ((pos[i][0] + pos[j][0]) // 2, (pos[i][1] + pos[j][1]) // 2)
    return


def process_all_instructions(instructions):
    pos = dict()

    while "SHOVEL" not in pos:
        for i, instruction in enumerate(instructions):
            for val in get_input_vals(instruction):
                if val not in pos:
                    break
            else:
                process_instruction(instruction, pos)
                del instructions[i]
    return pos["SHOVEL"]


def pr(x):
    return f"{x[0]},{x[1]}"


instructions = [l.strip() for l in sys.stdin.readlines()]
print("Step 1:", pr(process_all_instructions(instructions)))

import sys

ORDER = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def count_steps(prog):

    n = len(ORDER)
    steps = 0

    pos = ORDER["r"]
    for p in prog:
        new_pos = ORDER[p]
        if pos == new_pos:
            distance = n
        else:
            distance = (new_pos + n - pos) % n
        steps += distance
        pos = new_pos
    return steps


def rearrange(prog):
    return sorted(prog, key=lambda s: -ORDER[s])


prog = sys.stdin.readline().strip()


print("Part 1:", count_steps(prog))
print("Part 2:", count_steps(rearrange(prog)))

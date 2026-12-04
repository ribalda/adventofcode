import sys
from itertools import count


def count_corners_pos(forest, pos, ispart1):
    if ispart1 and forest[pos] != '#':
        return 0

    out = 0
    l, c = pos

    for z in count(start=1):
        if (l + z, c + z) not in forest:
            break
        if ispart1:
            rot = (0,)
        else:
            rot = range(z)
        for d in rot:
            if forest[(l, c + d)] != "#":
                continue
            if forest[(l + d, c + z)] != "#":
                continue
            if forest[(l + z, c + z - d)] != "#":
                continue
            if forest[(l + z - d, c)] != "#":
                continue
            out += 1

    return out


def count_corners(forest, ispart1):
    out = 0
    for x in count():
        if (x, 0) not in forest:
            break
        for y in count():
            if (x, y) not in forest:
                break
            out += count_corners_pos(forest, (x, y), ispart1)

    return out


forest = dict()
lines = sys.stdin.readlines()
for x, line in enumerate(lines):
    for y, v in enumerate(line.strip()):
        forest[(x, y)] = v


print("Part 1:", count_corners(forest, True))
print("Part 2:", count_corners(forest, False))

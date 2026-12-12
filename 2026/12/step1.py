import sys
from functools import cache
from math import isqrt
from collections import deque


def parse_map(lines):
    out = dict()
    for x, line in enumerate(lines.splitlines()):
        for y, val in enumerate(line.strip()):
            out[complex(x, y)] = val
    out["SIZE"] = isqrt(len(out))
    return out


def parse_wh(lines):
    out = dict()
    groups = lines.split("\n\n")
    for g in range(0, len(groups), 3):
        room = groups[g].strip()
        room = room[-3]
        recursive = parse_map(groups[g + 1])
        moundane = parse_map(groups[g + 2])
        out[room] = (recursive, moundane)

    return out


def get_paths(room_name, depth, pos, direction):
    if depth == 0:
        room = WH[room_name][1]
    else:
        room = WH[room_name][0]
    out = dict()
    distances = dict()
    todo = deque([(pos, direction, 0)])

    while todo:
        pos, d, step = todo.popleft()
        if pos not in room:
            if d in out and out[d] < step:
                continue
            out[d] = step
            continue

        if depth == 0:
            if room[pos] == "#":
                distance_direction = dict()
            else:
                distance_direction = {1: 1, -1: 1, 1j: 1, -1j: 1}
        else:
            distance_direction = get_distance_direction(room[pos], depth - 1, d)

        for new_d, l in distance_direction.items():
            new_step = step + l
            new_pos = pos + new_d
            if (new_pos, new_d) in distances and distances[
                (new_pos, new_d)
            ] <= new_step:
                continue
            distances[(new_pos, new_d)] = new_step
            todo.append((new_pos, new_d, new_step))
    return out


@cache
def get_distance_direction(room, depth, direction_from):
    if depth == 0:
        size = WH[room][1]["SIZE"]
    else:
        size = WH[room][0]["SIZE"]
    if direction_from == 1j:
        start_pos = [complex(i, 0) for i in range(size)]
    elif direction_from == -1j:
        start_pos = [complex(i, size - 1) for i in range(size)]
    elif direction_from == 1:
        start_pos = [complex(0, i) for i in range(size)]
    elif direction_from == -1:
        start_pos = [complex(size - 1, i) for i in range(size)]

    out = dict()

    for pos in start_pos:
        paths = get_paths(room, depth, pos, direction_from)
        for dist, l in paths.items():
            if dist in out and out[dist] < l:
                continue
            out[dist] = l
    return out


def part1(room, recursion, direction):
    return get_distance_direction(room, recursion + 1, direction)[direction] - 1


WH = parse_wh(sys.stdin.read())
print("Part 1:", part1("T", 8, 1j))

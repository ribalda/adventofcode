import sys
from collections import deque
from itertools import permutations
from math import isqrt
from z3 import Int, Solver, If, sat, Or, And


def get_graph(lines):
    out = dict()
    for line in lines:
        fr, to = line.strip().split("-")
        fr = int(fr)
        for t in to.split(","):
            t = int(t)
            if fr not in out:
                out[fr] = set()
            out[fr].add(t)
            if t not in out:
                out[t] = set()
            out[t].add(fr)
    return out


def distances_from(graph, start):
    out = {start: 0}
    todo = deque([(0, start)])
    while todo:
        distance, node = todo.popleft()
        new_distance = distance + 1
        for new_node in graph[node]:
            if new_node in out and out[new_node] <= new_distance:
                continue
            out[new_node] = new_distance
            todo.append((new_distance, new_node))
    return out


def zabs(x):
    return If(x >= 0, x, -x)


def manhattan(p1, p2):
    return zabs(p1[0] - p2[0]) + zabs(p1[1] - p2[1])


def part2(distances, knowns, unknown, sorted_distances):
    px = Int("x")
    py = Int("y")
    p = (px, py)
    top_left = (Int("tl_x"), Int("tl_y"))
    top_right = (Int("tr_x"), Int("tr_y"))
    bottom_left = (Int("bl_x"), Int("bl_y"))
    bottom_right = (Int("br_x"), Int("br_y"))
    s = Solver()

    side = isqrt(len(sorted_distances)) - 1
    corner_ids = sorted_distances[-4:]

    # Square geometry constraints
    s.add(top_right[0] == top_left[0] + side, top_right[1] == top_left[1])
    s.add(bottom_left[0] == top_left[0], bottom_left[1] == top_left[1] + side)
    s.add(bottom_right[0] == top_left[0] + side, bottom_right[1] == top_left[1] + side)

    # Manhattan distances to knowns
    for k, kp in knowns.items():
        s.add(manhattan(p, kp) == distances[k][unknown])

    # Corner assignment across the 8 valid square orientations
    corner_vars = [top_left, top_right, bottom_left, bottom_right]
    orientations = []
    for perm in permutations(corner_ids):
        if distances[perm[0]][perm[3]] != 2 * side:
            continue
        conds = []
        for c_id, c_pt in zip(perm, corner_vars):
            conds.append(manhattan(p, c_pt) == distances[unknown][c_id])
            for k, kp in knowns.items():
                conds.append(manhattan(kp, c_pt) == distances[k][c_id])
        orientations.append(And(*conds))
    s.add(Or(*orientations))

    out = set()
    while s.check() == sat:
        m = s.model()
        p = (m[px].as_long(), m[py].as_long())
        out.add(p)
        s.add(Or(px != p[0], py != p[1]))

    if not out:
        return None
    if len(out) > 1:
        print("Multiple candidates:", out)
    return next(iter(out))


graph = get_graph(sys.stdin.readlines())
distances = {x: distances_from(graph, x) for x in graph.keys()}
sum_distances = map(lambda x: (x, sum(distances[x].values())), distances.keys())
sorted_distances = [x[0] for x in sorted(sum_distances, key=lambda x: x[1])]
print("Part 1:", sorted_distances[0])

if len(graph) < 10:
    knowns = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    pos = 7
else:
    knowns = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    pos = 2026

print("Part 2:", part2(distances, knowns, pos, sorted_distances))

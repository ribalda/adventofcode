import sys
from collections import deque
from z3 import Int, Solver, If, sat, Or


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


def part2(distances, knowns, unknown, center):
    px = Int("x")
    py = Int("y")
    s = Solver()

    for k, (x1, y1) in knowns.items():
        s.add(zabs(px - x1) + zabs(py - y1) == distances[k][unknown])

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
center = min(sum_distances, key=lambda x: x[1])[0]
print("Part 1:", center)

if len(graph) < 10:
    knowns = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    pos = 7
else:
    knowns = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    pos = 2026

print("Part 2:", part2(distances, knowns, pos, center))

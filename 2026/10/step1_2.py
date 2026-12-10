import sys
import math
from collections import deque
import heapq


def process_robot(region, start):
    visited = set()
    pos = start
    todo = deque([(0, pos)])

    while todo:
        step, pos = todo.popleft()
        visited.add(pos)
        step += 1
        for inc in 1, -1, -1j, 1j:
            new_pos = pos + inc
            if new_pos in visited:
                continue
            v = region.get(new_pos, "#")
            if v == "#":
                continue
            if v == "S":
                return step
            todo.append((step, new_pos))
    return None


def process_robots(region):
    return sum([process_robot(region, x) for x in region["@"]])


def get_shelter_distance(region, pos, distance):
    todo = deque([(0, pos)])
    while todo:
        step, pos = todo.popleft()
        distance[pos] = step
        step += 1
        for inc in 1, -1, -1j, 1j:
            new_pos = pos + inc
            if new_pos in distance:
                continue
            v = region.get(new_pos, "#")
            if v == "#":
                continue
            todo.append((step, new_pos))


def process_robots_broadcast(region):
    distances = dict()
    for pos in region["S"]:
        get_shelter_distance(region, pos, distances)

    robots = region["@"]
    visited = set()
    visited.add(robots)

    def distance_sum(r):
        return sum([distances[x] for x in r])

    def distance_max(r):
        return max([distances[x] for x in r])

    dummy = 0
    step = 0
    todo = [(step + distance_max(robots), step, dummy, tuple(robots))]
    heapq.heapify(todo)

    while todo:
        _, step, _, robots = heapq.heappop(todo)
        step += 1
        for inc in 1, -1, -1j, 1j:
            new_robots = []
            for r in robots:
                new_r = r + inc
                if region[new_r] == "#":
                    new_r = r
                new_robots.append(new_r)
            new_robots = tuple(new_robots)
            if new_robots in visited:
                continue
            visited.add(new_robots)
            new_distance = distance_sum(new_robots)
            if new_distance == 0:
                print(step)
                return step
            dummy += 1
            heapq.heappush(
                todo, (step + distance_max(new_robots), step, dummy, new_robots)
            )
    return None


def get_region(region):
    out = dict()
    out["@"] = list()
    out["S"] = set()
    for x, line in enumerate(region.splitlines()):
        for y, val in enumerate(line.strip()):
            out[complex(x, y)] = val
            if val == "@":
                out["@"].append(complex(x, y))
            if val == "S":
                out["S"].add(complex(x, y))

    out["@"] = tuple(out["@"])
    return out


regions = sys.stdin.read().split("\n\n")
regions = [get_region(x) for x in regions]

print("Part 1:", math.prod([process_robots(x) for x in regions]))
print("Part 2:", math.prod([process_robots_broadcast(x) for x in regions]))

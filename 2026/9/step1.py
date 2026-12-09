import sys
from collections import deque


def get_circuit(lines):
    out = dict()
    for x, line in enumerate(lines):
        for y, v in enumerate(line.strip()):
            out[complex(x, y)] = v
    return out


CONNECTIONS = {
    "#": (),
    ".": (),
    "|": (-1, +1),
    "-": (-1j, +1j),
    "F": (1j, 1),
    "7": (-1j, 1),
    "L": (1j, -1),
    "J": (-1j, -1),
}


def get_connections(circuit, pos, val):
    connections = CONNECTIONS

    connected_to = set()
    for direction in connections[val]:
        if (pos + direction) not in circuit:
            return None
        if circuit[pos + direction] == ".":
            continue
        connected_to.add(pos + direction)

    connected_from = set()
    for direction in 1j, -1j, 1, -1:
        neighbour = pos + direction
        if neighbour not in circuit:
            continue
        for d2 in connections[circuit[neighbour]]:
            if neighbour + d2 == pos:
                connected_from.add(neighbour)

    if connected_from == connected_to:
        return connected_to
    return None


def is_valid(circuit, pos, val):
    if val == ".":
        return True
    return get_connections(circuit, pos, val) != None


def populate_circuit_cycle(circuit):
    do_change = False
    for pos in circuit:
        if circuit[pos] != ".":
            continue
        valid_wire = None
        for wire in "|", "-", "F", "7", "L", "J":
            if not is_valid(circuit, pos, wire):
                continue
            if valid_wire != None:
                valid_wire = None
                break
            valid_wire = wire
        if valid_wire:
            circuit[pos] = valid_wire
            do_change = True
    return do_change


def populate_circuit(circuit):
    while populate_circuit_cycle(circuit):
        pass


def calculate_circuit_time(circuit):
    time = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    if circuit == None:
        return 0

    out = 0
    for pos in circuit:
        v = time.get(circuit[pos], 0)
        if v == 0:
            continue
        out += v * int(1 + pos.real + (pos.imag * 1000))
    return out


def debug_circuit(circuit):
    x = 0
    while x in circuit:
        y = 0
        out = ""
        while complex(x, y) in circuit:
            out += circuit[complex(x, y)]
            y += 1
        print(out)
        x += 1
    print()


def are_we_done(circuit):
    for pos in circuit:
        if circuit[pos] == ".":
            return False
    return True


def solve_circuit(circuit):
    for pos in circuit:
        if circuit[pos] == ".":
            start_pos = pos
            break
    else:
        return circuit

    todo = deque([(circuit, start_pos, set())])

    while todo:
        circuit, pos, visited = todo.popleft()
        valid_wires = set()
        if circuit[pos] != ".":
            valid_wires = (circuit[pos],)
        else:
            valid_wires = "|", "-", "F", "7", "L", "J"

        for wire in valid_wires:
            if not is_valid(circuit, pos, wire):
                continue

            for c in CONNECTIONS[wire]:
                new_pos = pos + c
                if new_pos == start_pos and are_we_done(circuit):
                    return circuit
                if new_pos in visited:
                    continue
                new_visited = visited.copy()
                new_visited.add(pos)
                new_circuit = circuit.copy()
                new_circuit[pos] = wire
                todo.append((new_circuit, new_pos, new_visited))
    return None


circuit = get_circuit(sys.stdin.readlines())
populate_circuit(circuit)
print("Part 1:", calculate_circuit_time(circuit))
circuit = solve_circuit(circuit)
print("Part 2:", calculate_circuit_time(circuit))
# debug_circuit(circuit)

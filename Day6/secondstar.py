from collections import defaultdict


def get_shift(matrix, constraints):
    positions = {}
    for y, row in enumerate(matrix):
        for x, node in enumerate(row):
            positions[node] = (x, y)

    shifts = set()
    for node, (cx, cy) in constraints.items():
        if node not in positions:
            return None
        x, y = positions[node]
        shifts.add((cx - x, cy - y))

    if len(shifts) == 1:
        return next(iter(shifts))
    return None


def find(matrix, target):
    for y, row in enumerate(matrix):
        for x, node in enumerate(row):
            if node == target:
                return (x, y)
    return None


def orientations(m):
    variants = []
    for _ in range(2):
        for _ in range(4):
            variants.append(m)
            m = [list(row) for row in zip(*m[::-1])]
        m = [row[::-1] for row in m]
    return variants


def build_grid(lines):
    nodes = defaultdict(set)
    for line in lines:
        node, connections = line.split("-")
        for connection in connections.split(","):
            nodes[node].add(connection)
            nodes[connection].add(node)

    corner = next(n for n, neighbours in nodes.items() if len(neighbours) == 2)
    node_matrix = [[corner]]
    placed = {corner}

    current = next(iter(nodes[corner]))
    node_matrix[0].append(current)
    placed.add(current)

    while len(nodes[current]) != 2:
        candidates = nodes[current] - placed
        nxt = min(candidates, key=lambda n: len(nodes[n]))
        node_matrix[0].append(nxt)
        placed.add(nxt)
        current = nxt

    while True:
        prev_row = node_matrix[-1]
        new_row = []
        for node in prev_row:
            below = nodes[node] - placed
            if below:
                node_below = below.pop()
                new_row.append(node_below)
                placed.add(node_below)
        if not new_row:
            break
        node_matrix.append(new_row)

    return node_matrix


def main():
    with open("input.txt", "r") as f:
        lines = [line.strip() for line in f.read().splitlines() if line.strip()]

    node_matrix = build_grid(lines)

    constraints = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    for variant in orientations(node_matrix):
        shift = get_shift(variant, constraints)
        if shift is not None:
            pos = find(variant, "2026")
            x, y = pos
            print((x + shift[0], y + shift[1]))
            break

main()
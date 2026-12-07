from collections import defaultdict


def main():
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()

    nodes = defaultdict(set)

    for line in lines:
        node, connections = line.split("-")
        for connection in connections.split(","):
            nodes[node].add(connection)
            nodes[connection].add(node)

    node_matrix = [[]]

    corner = next(n for n, neighbours in nodes.items() if len(neighbours) == 2)
    node_matrix[0].append(corner)
    placed = {corner}

    right_neighbour = next(iter(nodes[corner]))
    current = right_neighbour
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
        if len(new_row) == 0:
            break
        node_matrix.append(new_row)

    width = len(node_matrix[0]) // 2 
    height = len(node_matrix) // 2
    print(node_matrix[height][width])

main()
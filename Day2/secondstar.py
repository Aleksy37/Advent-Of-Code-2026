from collections import Counter

def main():
    with open("input.txt") as f:
        route = list(f.read().strip())

    counts = Counter(route)
    nodes = "roygbv"
    n = len(nodes)

    order = ["r"] + [x for x in reversed(nodes) if x != "r"]

    prev, distance = "r", 0
    for node in order:
        c = counts[node]
        if c == 0:
            continue
        move = (nodes.index(node) - nodes.index(prev)) % n
        distance += (move or n) + (c - 1) * n
        prev = node

    print(f"made {len(route)} stops and traveled {distance} nodes")

main()
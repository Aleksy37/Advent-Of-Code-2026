def main():
    with open("input.txt") as f:
        route = f.read().strip()

    nodes = "roygbv"
    n = len(nodes)
    pos = {node: i for i, node in enumerate(nodes)}

    distance = sum(
        (pos[cur] - pos[prev]) % n or n
        for prev, cur in zip("r" + route, route)
    )
        
    print(f"made {len(route)} stops and traveled {distance} nodes")

main()
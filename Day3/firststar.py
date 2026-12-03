from collections import defaultdict

def main():
    with open("input.txt", "r") as f:
        matrix = [list(line.strip()) for line in f]

    trees = {(r,c) for r, row in enumerate(matrix) for c, char in enumerate(row) if char == "#"}

    count = 0
    row_cols = defaultdict(list)

    for r, c in trees:
        row_cols[r].append(c)

    for treeA in trees:
        r, c1 = treeA
        for c2 in row_cols[r]:
            if c2 <= c1:
                continue
            side = c2 - c1
            if (r + side, c1) in trees and (r + side, c2) in trees:
                count += 1

    print(count)

main()
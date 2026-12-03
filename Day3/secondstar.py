def main():
    with open("input.txt", "r") as f:
        matrix = [list(line.strip()) for line in f]

    trees = {(r,c) for r, row in enumerate(matrix) for c, char in enumerate(row) if char == "#"}

    count = 0
    
    for treeA in trees:
        r, c1 = treeA
        for treeB in trees:
            r2, c2 = treeB
            if r == r2 and c1 == c2:
                continue
            dr, dc = (r2 - r, c2 - c1)
            if (r + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
                count += 1

    print(count//4)

main()
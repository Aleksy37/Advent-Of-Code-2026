def in_bounds(matrix, row, col):
    return (
        len(matrix) > 0 
        and 0 <= row < len(matrix) 
        and 0 <= col < len(matrix[0])
    )

def calc_time(matrix):
    count = 0

    symbol_base = {}
    symbol_base["|"] = 2
    symbol_base["-"] = 3
    symbol_base["F"] = 5
    symbol_base["7"] = 7
    symbol_base["L"] = 11
    symbol_base["J"] = 13


    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            symbol = matrix[i][j]
            base = symbol_base.get(symbol, 0)
            count += base * (1 + i + (j * 1000))
    return count

def main():
    with open("input.txt", "r") as f:
        trace_matrix = [list(line.rstrip("\n")) for line in f]

    corner_coords = [(0, 0)]
    mtrx_len_wid = (len(trace_matrix), len(trace_matrix[0]))
    corner_coords.extend([(0, mtrx_len_wid[1] - 1), (mtrx_len_wid[0] - 1, 0 ), (mtrx_len_wid[0] - 1, mtrx_len_wid[1] - 1)])

    corner_val = ["F", "7", "L", "J"]
    for i in range(len(corner_coords)):
        x, y = corner_coords[i]
        trace_matrix[x][y] = corner_val[i]

    # Relationship between tiles stored as boolean tuple
    # True= Connected | False= Not Connected | None= Unknown
    # Order: Top, Left, Right, Bottom

    relationship_from_trace = {}
    relationship_from_trace["|"] = (True,False,False,True)
    relationship_from_trace["-"] = (False,True,True,False)
    relationship_from_trace["F"] = (False,False,True,True)
    relationship_from_trace["7"] = (False,True,False,True)
    relationship_from_trace["L"] = (True,False,True,False)
    relationship_from_trace["J"] = (True,True,False,False)

    trace_from_relationship = {v: k for k, v in relationship_from_trace.items()}
    relationship_from_trace["#"] = (False,False,False,False)

    progress = True
    while progress:
        progress = False
        for i in range(len(trace_matrix)):
            for j in range(len(trace_matrix[i])):
                if trace_matrix[i][j] != ".":
                    continue

                top = (i-1, j)
                left = (i, j-1)
                right = (i, j+1)
                bottom = (i+1, j)

                neighbours = [top, left, right, bottom]
                relationships = [None, None, None, None]

                for k in range(len(neighbours)):
                    if in_bounds(trace_matrix, *neighbours[k]) == False:
                        relationships[k] = False
                    else:
                        symbol = trace_matrix[neighbours[k][0]][neighbours[k][1]]
                        if symbol != ".":
                            relationships[k] = relationship_from_trace[symbol][-(k+1)]
                
                if relationships.count(True) != 2 and relationships.count(False) != 2:
                    continue
                fill = relationships.count(True) < 2
                relationships = [fill if val is None else val for val in relationships]
                trace_matrix[i][j] = trace_from_relationship[tuple(relationships)]
                progress = True
                
    print(calc_time(trace_matrix))                
main()
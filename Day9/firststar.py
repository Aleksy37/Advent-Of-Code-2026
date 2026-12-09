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

def corners(matrix):
    corner_coords = [(0, 0)]
    mtrx_len_wid = (len(matrix), len(matrix[0]))
    corner_coords.extend([(0, mtrx_len_wid[1] - 1), (mtrx_len_wid[0] - 1, 0 ), (mtrx_len_wid[0] - 1, mtrx_len_wid[1] - 1)])

    corner_val = ["F", "7", "L", "J"]
    for i in range(len(corner_coords)):
        x, y = corner_coords[i]
        matrix[x][y] = corner_val[i]
    return matrix

def deterministic_solve(matrix, relationship_dict, trace_dict):
    progress = True
    while progress:
        progress = False
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] != ".":
                    continue

                top = (i-1, j)
                left = (i, j-1)
                right = (i, j+1)
                bottom = (i+1, j)
                neighbours = [top, left, right, bottom]
                relationships = [None, None, None, None]
                for k in range(len(neighbours)):
                    if in_bounds(matrix, *neighbours[k]) == False:
                        relationships[k] = False
                    else:
                        symbol = matrix[neighbours[k][0]][neighbours[k][1]]
                        if symbol != ".":
                            relationships[k] = trace_dict[symbol][-(k+1)]
                
                if relationships.count(True) != 2 and relationships.count(False) != 2:
                    continue
                fill = relationships.count(True) < 2
                relationships = [fill if val is None else val for val in relationships]
                matrix[i][j] = relationship_dict[tuple(relationships)]
                progress = True
    return matrix

def main():
    with open("input.txt", "r") as f:
        trace_matrix = [list(line.rstrip("\n")) for line in f]

    trace_matrix = corners(trace_matrix)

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

    trace_matrix = deterministic_solve(trace_matrix, trace_from_relationship, relationship_from_trace)
                
    print(calc_time(trace_matrix))                
main()
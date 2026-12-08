import re
from collections import defaultdict


def missing_name(names, known_coordinates):
    missing = [n for n in names if n not in known_coordinates]
    if len(missing) == 1:
        return missing[0]
    return None


def main():
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()
    known_coordinates = {}
    clues_by_name = defaultdict(list)
 
    for line in lines:
        if "is at" in line:
            coord_name = re.findall(r'\b[A-Z]+\b', line)
            new_coords = re.findall(r'[+-]?\d+', line)
            known_coordinates[coord_name[0]] = tuple(int(x) for x in new_coords)
        elif "between" in line:
            coords_from_line = re.findall(r'\b[A-Z]+\b', line)
            dict_value = ("between", coords_from_line, None)
            for coord in coords_from_line:
                clues_by_name[coord].append(dict_value)
        elif "from" in line:
            offsets = []
            for c in re.findall(r'[+-]?\d+', line):
                offsets.append(int(c))
            coords_from_line = re.findall(r'\b[A-Z]+\b', line)
            dict_value = ("offset", coords_from_line, tuple(offsets))
            for coord in coords_from_line:
                clues_by_name[coord].append(dict_value)

    to_check = list(known_coordinates)
    while to_check:
        name = to_check.pop()
        for kind, names, offset in clues_by_name[name]:
            missing = missing_name(names, known_coordinates)
            if missing is not None:
                if kind == "offset" and missing == names[0]:
                    ref_pos_x, ref_pos_y = known_coordinates[names[1]]
                    target_pos_x, target_pos_y = ref_pos_x + offset[0], ref_pos_y + offset[1]
                    known_coordinates[missing] = (target_pos_x, target_pos_y)

                elif kind == "offset" and missing == names[1]:
                    ref_pos_x, ref_pos_y = known_coordinates[names[0]]
                    target_pos_x, target_pos_y = ref_pos_x - offset[0], ref_pos_y - offset[1]
                    known_coordinates[missing] = (target_pos_x, target_pos_y)

                elif kind == "between":
                    if missing == names[0]:
                        start_pos_x, start_pos_y = known_coordinates[names[1]]
                        end_pos_x, end_pos_y = known_coordinates[names[2]]
                        target_pos_x, target_pos_y =  (start_pos_x + end_pos_x) // 2, (start_pos_y + end_pos_y) // 2
                        known_coordinates[missing] = (target_pos_x, target_pos_y)
                    elif missing == names[1] or missing == names[2]:
                        pos = names.index(missing)
                        if pos == 1:
                            end_pos_x, end_pos_y = known_coordinates[names[2]]
                            middle_pos_x, middle_pos_y = known_coordinates[names[0]]
                            target_pos_x, target_pos_y = middle_pos_x - (end_pos_x - middle_pos_x), middle_pos_y - (end_pos_y - middle_pos_y)
                            known_coordinates[missing] = (target_pos_x, target_pos_y)
                        else:
                            start_pos_x, start_pos_y = known_coordinates[names[1]]
                            middle_pos_x, middle_pos_y = known_coordinates[names[0]]
                            target_pos_x, target_pos_y = middle_pos_x + (middle_pos_x - start_pos_x), middle_pos_y + (middle_pos_y - start_pos_y )
                            known_coordinates[missing] = (target_pos_x, target_pos_y)
                to_check.append(missing)
                 

    print(known_coordinates["SHOVEL"])
main()
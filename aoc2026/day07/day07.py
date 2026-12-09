def part1(data):
    rules = {}
    for line in data.strip().splitlines():
        if not line.strip():
            continue
        name = line.split()[0]
        rules[name] = line
    return get_coordinate("SHOVEL",rules)


def part2(data):
    rules = {}
    for line in data.strip().splitlines():
        if not line.strip():
            continue
        name = line.split()[0]
        rules[name] = line
    return get_coordinate("X",rules)
    

def get_coordinate(coord_id,dict):
    instruction = dict[coord_id]
    if "is at" in instruction:
        x , y =instruction.split("is at ")[1].split(",")
        return x,y
    if "from" in instruction:
        parts = instruction.split()
        from_x , from_y = get_coordinate(parts[-1],dict)
        dx, dy = parts[2].split(",")
        return int(dx) + int(from_x), int(dy) + int(from_y)
    if "is between" in instruction:
        parts = instruction.split()
        left_x , left_y = get_coordinate(instruction.split()[-1],dict)
        right_x , right_y = get_coordinate(instruction.split()[-3],dict)
        return (int(left_x) + int(right_x))//2, (int(left_y) + int(right_y))//2


    



if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
def part1(data):
    grid = [list(line) for line in data.strip().splitlines()]
    width = len(grid)
    length = len(grid[0])
    curr_width = 0
    curr_length = 0
    num_of_squares = 0

    while curr_width < width:
        max_width = width - curr_width
        curr_length = 0
        while curr_length < length:
            curr_position = grid[curr_width][curr_length]
            max_length = length - curr_length
            if curr_position == "#":
                if max_width!=1 or max_length!=1:
                    itr = 1
                    while (curr_length+itr) < length and (curr_width+itr) < width:
                        if grid [curr_width + itr][curr_length + itr]=="#" and grid [curr_width + itr][curr_length]=="#" and grid [curr_width][curr_length + itr]=="#":
                            num_of_squares +=1
                        itr +=1
            curr_length+=1
        curr_width +=1        
        
    return num_of_squares


def part2(data):
    grid = [list(line) for line in data.strip().splitlines()]
    rows = len(grid)
    cols = len(grid[0])
    squares = 0
    for r in range(rows):
        for c in range(cols):
            if grid [r][c] == "#":
                for r1 in range(rows):
                        for c1 in range(cols):
                            if (r1, c1) == (r, c):
                                continue
                            if grid [r1][c1] == "#":
                                a = r1 - r
                                b =c1 - c
                                point3 = (r1 + b, c1 - a)
                                point4 = (r + b, c - a)  
                                if in_grid(point3,rows,cols) and in_grid(point4,rows,cols) and grid[point3[0]][point3[1]] == "#" and grid[point4[0]][point4[1]] =="#":
                                    squares +=1
            

    return squares//4

def in_grid(point, rows, cols):
    r, c = point
    return 0 <= r < rows and 0 <= c < cols


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
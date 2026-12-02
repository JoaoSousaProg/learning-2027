import time
from collections import Counter

def part1(data):
    TRACK = "roygbv"
    position = 0
    distance_travelled = 0

    for next_checkpoint in data.strip():
        while True:
            position = (position + 1) % len(TRACK)
            distance_travelled+=1
            if TRACK[position] == next_checkpoint:
                break 
        
    
    return distance_travelled


def part2(data):
    LONG_DISTANCE_PATH = "rvbgyo"
    count = Counter(data.strip())
    new_path =""

    for checkpoint in LONG_DISTANCE_PATH:
        new_path += checkpoint * count[checkpoint]
         
    return part1(new_path)


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
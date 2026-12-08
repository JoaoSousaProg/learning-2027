from collections import Counter
from collections import defaultdict


def part1(data):
    neighbours = defaultdict(set)
    fileText = data
    """while len(connections) > 1"""
    for line in fileText.strip().splitlines():
        center , ends = line.split("-")
        for end in ends.split(","):
            neighbours[int(center)].add(int(end))
            neighbours[int(end)].add(int(center))
    while len(neighbours) > 1:
    # 1. find the outer layer
        outer = set()
        for number, links in neighbours.items():
            if len(links) < 4:
                outer.add(number)

        # 2. remove the outer numbers themselves
        for number in outer:
            del neighbours[number]

        # 3. remove them from everyone else's links
        for number, links in neighbours.items():
            links -= outer

    centre = list(neighbours)[0]
    return centre


def part2(data):
    return 0


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
from collections import Counter

def part1(data):

    counts = Counter(data.splitlines())
    result = 1
    for value,count in counts.most_common(3):
        result = result * int(value)
    return result


def part2(data):
    counts = Counter(data.splitlines())
    result = 1
    everything = counts.most_common()
    for value,count in everything[-3:]:
        result = result * int(value)
    return result

if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
from collections import Counter


def part1(data):
    total_instructions = 0
    for line in data.strip().splitlines():
        k=1
        while k <= len(line):
            rows = [line[i:i + k] for i in range(0, len(line), k)]
            for c in range(k):
                column = [row[c] for row in rows if c < len(row)]
                counts = Counter(column)          
                counts.pop("?", None)  
                if len(counts) > 1:
                    break
            else:
                total_instructions += k
                break
            k+=1
    return total_instructions


def part2(data):
    data = data.replace("\n", "")
    return part1(data)


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
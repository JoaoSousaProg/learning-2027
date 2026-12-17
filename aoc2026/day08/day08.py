def part1(data):
    lines = data.splitlines()
    seed = lines[0].replace("Seed: ","")
    password_start = lines[1].replace("Password start: ","")
    password_length = lines[2].replace("Password length: ","")
    length_needed = int(password_length) + int(password_start)
    print(seed,password_start,password_length)
    n = 0
    current_seed = seed
    while len(current_seed) < length_needed:
        current_seed += current_seed[n:(n+n +1)][::-1]
        n+=1
    return current_seed[int(password_start)-1: (int(password_start) -1 + int(password_length))]

def part2(data):
    lines = data.splitlines()
    seed = lines[0].replace("Seed: ","")
    password_start = int(lines[1].replace("Password start: ","")) + 100000000000000
    password_length = int(lines[2].replace("Password length: ",""))
    length_needed = password_length + password_start
    print(seed,password_start,password_length)
    n = 0
    current_seed = seed
    while len(current_seed) < length_needed:
        current_seed += current_seed[n:(n+n +1)][::-1]
        n+=1
    return current_seed[password_start-1: password_start -1 + password_length]
   

if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
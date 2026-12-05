def part1(data):
    buttons = data.split()
    combos = [0]
    max_combo_length = 3
    i = 0
    while i < max_combo_length:
        combos_aux = combos.copy()
        for value in combos_aux:
            for button in buttons:
                new_value = press(value, button)
                if(new_value not in combos and new_value!=0):
                    combos.append(new_value)
        i+=1
    return sum(combos)


def part2(data):
    buttons = data.split()
    combos = [0]
    seen = set(combos)
    while True:
        can_break = True
        combos_aux = combos.copy()
        for value in combos_aux:
            for button in buttons:
                new_value = press(value, button)
                if(new_value not in seen and new_value!=0 and len(str(new_value))<5):
                    can_break = False
                    combos.append(new_value)
                    seen.add(new_value)
        if can_break:
            break
    return sum(combos)
    
    

def press(value: int, button: str) -> int:
    button = button.strip("[]")
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        return value // 10
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if value == 0:
        return int(button)
    return int(str(value) + button)


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()

    print(part1(data))
    print(part2(data))
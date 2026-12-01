from ..utils.runner import run


def part_a(input_str):
    line = input_str
    up = line.count("(")
    down = line.count(")")
    return up - down


def part_b(input_str):
    line = input_str
    num = 0

    for i, char in enumerate(line):
        if char == "(":
            num += 1
        elif char == ")":
            num -= 1

        if num == -1:
            return i + 1

    return num


run(2015, 1, part_a, part_b)

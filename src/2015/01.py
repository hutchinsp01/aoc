from ..utils.api import get_input, get_test_input

input_str = get_input(2015, 1)
test_input_str = get_test_input(2015, 1)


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


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

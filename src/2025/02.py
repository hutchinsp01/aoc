import re

from ..utils.api import get_input, get_test_input

input_str = get_input(2025, 2)
test_input_str = get_test_input(2025, 2)


def part_a(input_str):
    num = 0
    codes = re.split(r"[,-]", input_str)
    regex = re.compile(r"^(.*)\1$")
    for f, l in zip(codes[::2], codes[1::2]):
        for i in range(int(f), int(l) + 1):
            if regex.search(str(i)):
                num += i
    return num


def part_b(input_str):
    num = 0
    codes = re.split(r"[,-]", input_str)
    regex = re.compile(r"^(.+)\1+$")
    for f, l in zip(codes[::2], codes[1::2]):
        for i in range(int(f), int(l) + 1):
            if regex.search(str(i)):
                num += i
    return num


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

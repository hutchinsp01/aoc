import re

from ..utils.runner import run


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


run(2025, 2, part_a, part_b)

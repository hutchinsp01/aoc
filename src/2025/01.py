import itertools
import re

from ..utils.api import get_input, get_test_input
from ..utils.common import (
    Grid,
    Point,
    VectorDicts,
    Vectors,
    binary_search,
    get_factors,
    to_base_n,
)

input_str = get_input(2025, 1)
test_input_str = get_test_input(2025, 1)


def part_a(input_str):
    lines = input_str.splitlines()
    score = 0
    num = 50

    for line in lines:
        dir = line[0]
        number = int(line[1:])

        if dir == 'L':
            num -= number
        elif dir == 'R':
            num += number

        num %= 100
        if num == 0:
            score += 1

    return score


def part_b(input_str):
    lines = input_str.splitlines()
    score = 0
    num = 50

    for line in lines:
        dir = line[0]
        number = int(line[1:])

        # LOL, I kept having off by 1 errors, so lets just not do div math
        for _ in range(number):
            if dir == 'L':
                num -= 1
                if num < 0:
                    num = 99
            elif dir == 'R':
                num += 1
                if num > 99:
                    num = 0
            
            if num == 0:
                score += 1

    return score


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

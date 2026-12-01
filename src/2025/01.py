import itertools
import re

from ..utils.common import (
    Grid,
    Point,
    VectorDicts,
    Vectors,
    binary_search,
    get_factors,
    to_base_n,
)
from ..utils.runner import run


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


run(2025, 1, part_a, part_b)

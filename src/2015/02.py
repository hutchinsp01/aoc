import itertools
import re
from math import prod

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

input_str = get_input(2015, 2)
test_input_str = get_test_input(2015, 2)


def part_a(input_str):
    lines = input_str.splitlines()
    num = 0

    for line in lines:
        sides = [int(x) for x in line.split("x")]
        faces = [x * y for x,y in itertools.combinations(sides, 2)]
        num += 2 * sum(faces) + min(faces)

    return num


def part_b(input_str):
    lines = input_str.splitlines()
    num = 0

    for line in lines:
        sides = [int(x) for x in line.split("x")]
        ribbon = 2 * sum(sorted(sides)[:2])
        bow = prod(sides)
        num += ribbon + bow

    return num


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

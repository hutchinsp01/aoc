from ..utils.runner import run
import math
from collections import Counter


def part_a(input_str):
    return math.prod(int(x[0]) for x in Counter(input_str.splitlines()).most_common()[:3])

def part_b(input_str):
    return math.prod(int(x[0]) for x in Counter(input_str.splitlines()).most_common()[-3:])

run(2026, 1, part_a, part_b)

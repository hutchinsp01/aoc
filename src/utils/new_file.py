import os

l = filter(lambda x: "__" not in x and ".py" in x, os.listdir("src"))
l = list(l)
n = int(sorted(l)[-1][:2]) + 1 if len(l) > 0 else 1


DEFAULT_FILE = f"""
import itertools
import re

from utils.api import get_input, get_test_input
from utils.common import (
    Grid,
    Point,
    VectorDicts,
    Vectors,
    binary_search,
    get_factors,
    to_base_n,
)

input_str = get_input({n})
test_input_str = get_test_input({n})


def part_a(input_str):
    lines = input_str.splitlines()
    num = 0

    for line in lines:
        continue

    return num


def part_b(input_str):
    lines = input_str.splitlines()
    num = 0

    for line in lines:
        continue
    return num


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))
"""

path = f"src/{n:02d}.py"
with open(path, "w") as f:
    f.write(DEFAULT_FILE)

test_path = f"inputs/2025/{n:02d}.test"
with open(test_path, "w") as f:
    f.write("")

print(f"Enter your solution in {path}")

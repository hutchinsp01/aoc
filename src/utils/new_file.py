import os
import sys
from pathlib import Path

def get_next_day(year=2025):
    year_dir = Path(f"src/{year}")
    if year_dir.exists():
        l = filter(lambda x: "__" not in x and ".py" in x, os.listdir(year_dir))
        l = list(l)
        n = int(sorted(l)[-1][:2]) + 1 if len(l) > 0 else 1
    else:
        n = 1
    return n

year = int(sys.argv[1]) if len(sys.argv) > 1 else 2025
day = int(sys.argv[2]) if len(sys.argv) > 2 else get_next_day(year)


DEFAULT_FILE = f"""import itertools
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

input_str = get_input({year}, {day})
test_input_str = get_test_input({year}, {day})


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

# Create year directory if it doesn't exist
year_dir = Path(f"src/{year}")
year_dir.mkdir(exist_ok=True)
if not (year_dir / "__init__.py").exists():
    (year_dir / "__init__.py").touch()

path = f"src/{year}/{day:02d}.py"
with open(path, "w") as f:
    f.write(DEFAULT_FILE)

test_path = f"inputs/{year}/{day:02d}.test"
test_dir = Path(f"inputs/{year}")
test_dir.mkdir(parents=True, exist_ok=True)
with open(test_path, "w") as f:
    f.write("")

print(f"Enter your solution in {path}")

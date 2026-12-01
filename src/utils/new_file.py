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


run({year}, {day}, part_a, part_b)
"""

path = f"src/{year}/{day:02d}.py"
if Path(path).exists():
    sys.exit(f"{path} already exists, not overwriting it")

# Create year directory if it doesn't exist
year_dir = Path(f"src/{year}")
year_dir.mkdir(exist_ok=True)
if not (year_dir / "__init__.py").exists():
    (year_dir / "__init__.py").touch()

with open(path, "w") as f:
    f.write(DEFAULT_FILE)

test_path = f"inputs/{year}/{day:02d}.test"
test_dir = Path(f"inputs/{year}")
test_dir.mkdir(parents=True, exist_ok=True)
Path(test_path).touch()  # keeps any example already pasted in

print(f"Enter your solution in {path}")

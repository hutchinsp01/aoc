import itertools
import re
from pydantic import BaseModel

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

input_str = get_input(2025, 12)
test_input_str = get_test_input(2025, 12)


class Tree(BaseModel):
    width: int
    height: int
    presents: list[int]

def parse(input_str) -> tuple[list[str], list[Tree]]:
    presents = []
    trees = []
    *presents_str, trees_str = input_str.split("\n\n")
    for present_str in presents_str:
        present_lines = present_str.splitlines()
        presents.append([line.strip() for line in present_lines[1:]])

    for tree_str in trees_str.splitlines():
        dim, counts = tree_str.split(": ")
        width, height = map(int, dim.split("x"))
        presents_counts = list(map(int, counts.split(" ")))
        trees.append(Tree(width=width, height=height, presents=presents_counts))

    return presents, trees
        


def part_a(input_str):
    presents, trees = parse(input_str)
    smallest = 0
    largest = 0
    presents_under_tree = []
    for tree in trees:
        area = tree.width * tree.height
        small_present_sum = sum(["".join(presents[i]).count("#")*c for i,c in enumerate([i for i in tree.presents])])
        if area <= small_present_sum:
            smallest += 1

        num_presents = sum(tree.presents)
        presents_under_tree.append(num_presents)

        max_presents = tree.width // 3 * tree.height // 3
        if num_presents <= max_presents:
            largest += 1

    return smallest, largest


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

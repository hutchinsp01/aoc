from functools import cache

from ..utils.api import get_input, get_test_input
from ..utils.common import (
    Grid,
    Point,
)

input_str = get_input(2025, 7)
test_input_str = get_test_input(2025, 7)


def part_a(input_str):
    num = 0
    grid = Grid(input_str.splitlines())
    start = grid.all_points_matching("S").pop()
    max_y = grid.height
    
    vis = set()
    points = [start]

    while points:
        point = points.pop()
        if point in vis:
            continue

        vis.add(point)

        if point.y == max_y - 1:
            continue

        if grid.value_at_point(point) == "^":
            num += 1
            points.append(Point(point.x + 1, point.y))
            points.append(Point(point.x - 1, point.y))
        else:
            points.append(Point(point.x, point.y + 1))

    return num


@cache
def recurse(point):
    if point.y == max_y - 1:
        return 1
    if point not in vis:
        return 0
    if grid.value_at_point(point) == "^":
        return recurse(Point(point.x + 1, point.y)) + recurse(Point(point.x - 1, point.y))
    if grid.value_at_point(point) == "." or grid.value_at_point(point) == "S":
        return recurse(Point(point.x, point.y + 1))
    
    raise ValueError("Shouldnt be traversing this")

def part_b(input_str):
    global max_y
    global vis
    global grid
    grid = Grid(input_str.splitlines())
    start = grid.all_points_matching("S").pop()
    max_y = grid.height
    
    vis = set()
    points = [start]

    while points:
        point = points.pop()
        if point in vis:
            continue

        vis.add(point)

        if point.y == max_y - 1:
            continue

        if grid.value_at_point(point) == "^":
            points.append(Point(point.x + 1, point.y))
            points.append(Point(point.x - 1, point.y))
        else:
            points.append(Point(point.x, point.y + 1))

    return recurse(start)


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

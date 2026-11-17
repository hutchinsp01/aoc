from ..utils.api import get_input, get_test_input
from ..utils.common import Grid

input_str = get_input(2025, 4)
test_input_str = get_test_input(2025, 4)


def remove_rolls(grid):
    count = 0
    for point in grid.all_points_matching("@"):
        count_adj = 0
        for adj in grid.get_adjacent_points(point, include_diagonals=True):
            if grid.value_at_point(adj) in ("@", "x"):
                count_adj += 1
        if count_adj < 4:
            grid.set_value_at_point(point, "x")
            count += 1

    for point in grid.all_points_matching("x"):
        grid.set_value_at_point(point, ".")
    
    return count

def part_a(input_str):
    grid = Grid(input_str.splitlines())
    return remove_rolls(grid)


def part_b(input_str):
    num = 0
    grid = Grid(input_str.splitlines())

    while True:
        removed = remove_rolls(grid)
        num += removed
        if removed == 0:
            break

    return num


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

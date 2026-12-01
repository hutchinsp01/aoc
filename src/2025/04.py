from ..utils.common import Grid
from ..utils.runner import run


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


run(2025, 4, part_a, part_b)

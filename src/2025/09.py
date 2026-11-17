import itertools

from ..utils.api import get_input, get_test_input

input_str = get_input(2025, 9)
test_input_str = get_test_input(2025, 9)


def part_a(input_str):
    lines = input_str.splitlines()
    points = []

    for line in lines:
        x,y = map(int, line.split(","))
        points.append((x,y))

    max_area = 0
    for (x1,y1), (x2,y2) in itertools.combinations(points, 2):
        area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
        if area > max_area:
            max_area = area

    return max_area


# Ripped from stack overflow
def ccw(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

# Ripped from stack overflow
def is_point_in_polygon(x, y, poly):
    n = len(poly)
    inside = False

    p1x, p1y = poly[n-1]

    for i in range(n):
        p2x, p2y = poly[i]

        # Seperate check for points on edge
        cross_product = ccw((p1x, p1y), (p2x, p2y), (x, y))
        if cross_product == 0:
            if min(p1x, p2x) <= x <= max(p1x, p2x) and \
               min(p1y, p2y) <= y <= max(p1y, p2y):
                return True

        if y > min(p1y, p2y):
            if y <= max(p1y, p2y):
                if x <= max(p1x, p2x):
                    xints = p1x
                    if p1y != p2y:
                        xints = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                    if p1x == p2x or x <= xints:
                        inside = not inside

        p1x, p1y = p2x, p2y

    return inside



def part_b(input_str):
    lines = input_str.splitlines()
    points = []
    edges = []

    prev = None
    for line in lines:
        x,y = map(int, line.split(","))
        points.append((x,y))
        if prev:
            edges.append((prev, (x,y)))
        prev = (x,y)

    edges.append((points[-1], points[0]))
    
    max_area = 0
    for (x1,y1), (x2,y2) in itertools.combinations(points, 2):
        rec_points = [
            (x1,y1),
            (x2,y1),
            (x2,y2),
            (x1,y2),
        ]
        inside = [is_point_in_polygon(x,y,points) for x,y in rec_points]
        if not all(inside):
            continue
        area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
        if area > max_area:
            max_area = area

    return max_area


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

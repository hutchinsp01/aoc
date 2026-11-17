from ..utils.api import get_input, get_test_input

input_str = get_input(2025, 5)
test_input_str = get_test_input(2025, 5)


def part_a(input_str):
    fresh = set()
    fresh_lines, ingredients = input_str.split("\n\n")

    fresh_ranges = []
    for line in fresh_lines.splitlines():
        start, end = line.split("-")
        fresh_ranges.append((int(start), int(end)))

    for x in ingredients.split("\n"):
        if not x:
            continue
        val = int(x)
        for r in fresh_ranges:
            if r[0] <= val <= r[1]:
                fresh.add(val)
                break

    return len(fresh)


def part_b(input_str):
    fresh_lines, _ = input_str.split("\n\n")
    
    fresh_ranges = []
    for line in fresh_lines.splitlines():
        start, end = line.split("-")
        fresh_ranges.append((int(start), int(end)))

    merged_ranges = []
    for start, end in sorted(fresh_ranges):
        if merged_ranges and start <= merged_ranges[-1][1] + 1:
            merged_ranges[-1] = (merged_ranges[-1][0], max(merged_ranges[-1][1], end))
        else:
            merged_ranges.append((start, end))

    num = 0
    for start, end in merged_ranges:
        num += end - start + 1

    return num


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

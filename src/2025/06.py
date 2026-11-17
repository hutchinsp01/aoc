from ..utils.api import get_input, get_test_input
from math import prod


input_str = get_input(2025, 6)
test_input_str = get_test_input(2025, 6)


def part_a(input_str):
    lines = input_str.splitlines()
    num = 0
    problems = []

    for i, line in enumerate(lines):
        nums = line.split()
         
        for j, n in enumerate(nums):
            if i == 0:
                problems.append([n])
                continue
            problems[j].append(n)

    for problem in problems:
        action = problem.pop().strip()
        nums = [int(n) for n in problem]
        num += prod(nums) if action == "*" else sum(nums)

    return num


def part_b(input_str):
    lines = input_str.splitlines()
    total = 0
    problems = []

    cur = 0
    for i in range(len(lines[0])):
        if not all(line[i] == " " for line in lines) or i == len(lines[0]) - 1:
            continue
        problems.append([line[cur:i] for line in lines])
        cur = i + 1

    for problem in problems:
        action = problem.pop().strip()

        nums = []
        for _ in range(len(problem[0])):
            num = ""
            for i, n in enumerate(problem):
                p, problem[i] = n[0], n[1:]
                num += p.strip()
            nums.append(int(num))

        total += prod(nums) if action == "*" else sum(nums)

    return total

print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

from math import prod

from ..utils.runner import run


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

run(2025, 6, part_a, part_b)

from ..utils.runner import run


def part_a(input_str):
    lines = input_str.splitlines()
    num = 0

    for battery in lines:
        loc_max = 0
        for i in range(len(battery) - 1):
            for j in range(i + 1, len(battery)):
                total = battery[i] + battery[j]
                loc_max = max(loc_max, int(total))
        num += loc_max

    return num


def part_b(input_str):
    lines = input_str.splitlines()
    num = 0
    for battery in lines:
        while len(battery) > 12:
            best_num = -1
            pop_index = 0
            for i in range(len(battery)):
                loc_num = int(battery[:i] + battery[i + 1:])
                if loc_num > best_num:
                    best_num = loc_num
                    pop_index = i

            battery = battery[:pop_index] + battery[pop_index + 1 :]

        num += int("".join(battery))


    return num


run(2025, 3, part_a, part_b)

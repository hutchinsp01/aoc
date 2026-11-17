from functools import cache

from ..utils.api import get_input, get_test_input

input_str = get_input(2025, 11)
test_input_str = get_test_input(2025, 11)


def parse(input_str):
    devices = {}
    for line in input_str.splitlines():
        device, outputs = line.split(": ")
        devices[device] = outputs.split(" ")

    return devices

@cache
def traverse(device: str, dac: bool, fft: bool) -> int:
    if device == "out": 
        return 1 if dac and fft else 0
    return sum(traverse(d, dac or (device == "dac"), fft or (device == "fft")) for d in devices[device])


def part_a(input_str):
    global devices
    devices = parse(input_str)
    return traverse("you", 1, 1)


def part_b(input_str):
    return traverse("svr", 0, 0)


print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

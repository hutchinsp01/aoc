from functools import cache

from ..utils.runner import run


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


run(2025, 11, part_a, part_b, test=False)

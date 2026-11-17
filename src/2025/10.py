import re
import bisect
from z3.z3 import *

from ..utils.api import get_input, get_test_input

input_str = get_input(2025, 10)
test_input_str = get_test_input(2025, 10)


class Machine:
    len: int
    light_diagram: int # represented as binary
    buttons: list[list[int]]
    bin_buttons: list[int]
    joltage: list[int]
    joltage_multiple: int

    def __init__(
        self,
        len: int,
        light_diagram: int, # represented as binary
        buttons: list[list[int]],
        bin_buttons: list[int],
        joltage: list[int],
        joltage_multiple: int,
    ):
        self.len = len
        self.light_diagram = light_diagram
        self.buttons = buttons
        self.bin_buttons = bin_buttons
        self.joltage = joltage
        self.joltage_multiple = joltage_multiple

    def __hash__(self):
        return hash(
            (
                self.light_diagram,
                tuple(b for b in self.buttons),
                tuple(self.joltage),
            )
        )


def parse_input(input_str: str) -> list[Machine]:
    machines: list[Machine] = []
    for line in input_str.splitlines():
        lds, *bts, jlts = re.findall(
            r"\[([.#]+)\]|\(([\d,]+)\)|\{([\d,]+)\}", line
        )
        buttons = [[int(x) for x in b[1].split(",")] for b in bts]
        bin_buttons = [
            int("".join("1" if i in button else "0" for i in range(len(lds[0]))), 2)
            for button in buttons
        ]
        joltage = [int(x) for x in jlts[2].split(",")]
        bin_light_diagram = int("".join(lds[0].replace(".", "0").replace("#", "1")), 2)
        machines.append(
            Machine(
                len=len(lds[0]),
                light_diagram=bin_light_diagram,
                buttons=buttons,
                bin_buttons=bin_buttons,
                joltage=joltage,
                joltage_multiple=1,

            )
        )

    return machines

def press_button_a(state: int, button: int) -> int:
    return state ^ button


def part_a(input_str):
    machines = parse_input(input_str)
    num = 0
    
    for i, machine in enumerate(machines):
        vis: set[int] = set()
        next: list[tuple[int, int]] = []
        bisect.insort(next, (0, int("0" * machine.len, 2)))
        vis.add(int("0" * machine.len, 2))

        while next:
            presses, state = next.pop(0)
            if state == machine.light_diagram:
                num += presses
                break
            for button in machine.bin_buttons:
                new_state = press_button_a(state, button)
                if new_state in vis:
                    continue

                vis.add(new_state)
                bisect.insort(next, (presses + 1, new_state))

    return num


def press_button_b(state: list[int], button: int) -> list[int]:
    new_state = state[:]
    for i in range(len(new_state)):
        if (button >> i) & 1:
            new_state[i] += 1
    return new_state


def part_b(input_str):
    machines = parse_input(input_str)
    num = 0

    for i, machine in enumerate(machines):
        solver = Optimize()
        presses = [Int(f"p{i}") for i in range(len(machine.buttons))]

        for p in presses:
            solver.add(p >= 0)

        for i, tot in enumerate(machine.joltage):
            eq = []
            for j, button in enumerate(machine.buttons):
                if i in button:
                    eq.append(presses[j])
            solver.add(Sum(eq) == tot)

        solver.minimize(Sum(presses))

        if solver.check() == sat:
            model = solver.model()
            num += sum(model.evaluate(p).as_long() for p in presses)
        
    return num


print("## TEST ##")
print(part_a(test_input_str))
print(part_b(test_input_str))
print("## REAL ##")
print(part_a(input_str))
print(part_b(input_str))

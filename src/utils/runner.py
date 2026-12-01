import argparse

from .api import get_input, get_test_input

PARTS = ("a", "b")
INPUTS = ("test", "real")


def _selection():
    """Read which parts and inputs to run from the command line, e.g. `test a`.

    Leaving out parts runs both parts; leaving out inputs runs both inputs.
    `prod` is accepted as another name for `real`.
    """
    parser = argparse.ArgumentParser(
        prog="make run <year> <day>",
        description="Run a solution. Defaults to both parts on both inputs.",
    )
    parser.add_argument(
        "only", nargs="*", choices=[*PARTS, *INPUTS, "prod"], metavar="a|b|test|real"
    )
    chosen = {"real" if c == "prod" else c for c in parser.parse_args().only}
    parts = [p for p in PARTS if p in chosen] or list(PARTS)
    inputs = [i for i in INPUTS if i in chosen] or list(INPUTS)
    return parts, inputs, chosen


def _print_parts(input_str, funcs, parts):
    for part in parts:
        print(funcs[part](input_str))


def run(year, day, part_a, part_b, *, test=True, test_part_a=None, test_part_b=None):
    """Run both parts on the test input, if there is one, then on the real input.

    Command-line arguments narrow this down: `a` or `b` for one part, `test` or
    `real` for one input, e.g. `make run 2026 1 test a`.

    test=False skips the test run, e.g. when parts share cached state between calls.
    test_part_a / test_part_b replace a part for the test run only, e.g. when the
    example uses a smaller value: test_part_a=lambda s: part_a(s, connections=10)
    """
    parts, inputs, chosen = _selection()

    # Optional example download: delete these two lines and src/utils/examples.py
    # to remove it (see that file)
    from .examples import fill_example
    fill_example(year, day)

    if "test" in inputs:
        if not test:
            if "test" in chosen:
                print("WARNING: this day turns off the test run (test=False)")
        else:
            test_input = get_test_input(year, day)
            if test_input is not None:
                print("## TEST ##")
                funcs = {"a": test_part_a or part_a, "b": test_part_b or part_b}
                _print_parts(test_input, funcs, parts)

    if "real" in inputs:
        real_input = get_input(year, day)
        print("## REAL ##")
        _print_parts(real_input, {"a": part_a, "b": part_b}, parts)

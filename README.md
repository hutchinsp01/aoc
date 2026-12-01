# Advent of code setup

Jumpstart your Advent of Code experience. Automate input downloads and easily create templates for your solutions, so you can focus on solving the challenges.

## Setup
Run `make setup`, this will create the `inputs` directory and the `session.cookie` file, please remember to fill the latter with your session cookie to auto-download inputs, and add a newline after it, just in case.
To find it on Chrome: right-click, inspect, Application tab, Storage, Cookies, session.

If you plan on making a fork public, you might want to add this file to `.gitignore`.

## Creating a new solution

```make new``` creates a new file for today, it checks for the files in `src/` and creates the "next int" one. On the first run it will create `01.py`, later `02.py`, and so on.

A new solution is initialized as follows (imports trimmed):
```
from ..utils.runner import run


def part_a(input_str):
    ...


def part_b(input_str):
    ...


run(2026, 1, part_a, part_b)
```
`run` calls both parts on the example in `inputs/<YEAR>/<DAY>.test` first, then on your real input, downloading it if it is not on disk yet. If the test file is missing or empty, it prints a warning and skips the test run.

`run` also takes a few options for days that need them:
- `test=False` skips the test run, e.g. when the parts share cached state between calls.
- `test_part_a=` / `test_part_b=` swap in a different function for the test run only, e.g. `test_part_a=lambda s: part_a(s, connections=10)` when the example uses a smaller value.

## Running a new solution

From the main directory, run `make run <YEAR> <DAY>`, e.g. `make run 2026 1`.
This runs `uv run python -m src.2026.01`, which tries the solution on `inputs/2026/01.test` first and then on your real input.

Add `a` or `b` to run one part, and `test` or `real` (or `prod`) to run one input. They combine in any order:
- `make run 2026 1 a`: part a on both inputs
- `make run 2026 1 test`: both parts on the test input only, without downloading the real one
- `make run 2026 1 real b`: part b on the real input only

## Example inputs (optional)
The run that first downloads a day's real input also guesses the puzzle's example and saves it to `inputs/<YEAR>/<DAY>.test`, unless that file already has content. The guess is the first code block after a paragraph saying "For example", so check it against the puzzle and fix the file when it's wrong (e.g. when part 2 has its own example).

For days whose input you already have, run `make example <YEAR> <DAY>`. It never overwrites a `.test` file with content, so empty or delete the file first to fetch again.

To remove this feature, delete `src/utils/examples.py`, the marked block in `src/utils/runner.py`, the `example` target in the makefile and this section.

## Pretty README
`make readme` creates a cool `README.md` file with a list of the solutions in the source directory, with working links. Note that this original readme will be overwritten.
If you want to use this, please edit `src/utils/build_md.py` with the correct repository link.
Also, the `parse` method could be extended to display what you want for each solution. For instance, by uncommenting line 8, and renaming your files like `DAY_Cool_Problem_name.py`, you will get a list entry like `DAY. Cool Problem name`.

## Solving other years
Every year lives in its own `src/<YEAR>/` folder. Pass the year to make, e.g. `make new 2026` or `make run 2026 1`. Without a year, `make new` uses the default set in `src/utils/new_file.py`.

--- 
If you found this useful please leave a star, or even better get in touch! Happy coding :christmas_tree:
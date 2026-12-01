"""Guess a day's example input from its puzzle page (optional and self-contained).

The example is usually the first code block after a paragraph that says
"For example", so that's what gets saved to inputs/<year>/<day>.test. It's a
guess: check it against the puzzle, and fix or replace the file when it's wrong.
A .test file that already has content is never overwritten.

Used two ways:
  - run() calls fill_example() on the run that first downloads a day's real
    input, so new days get their example automatically
  - `make example <year> <day>` fetches it on demand, e.g. for older days

To remove this feature, delete this file, the marked block in
src/utils/runner.py, the `example` target in the makefile and the
"Example inputs" section of the README.
"""

import sys
from html.parser import HTMLParser
from os import makedirs
from os.path import dirname, exists, getsize

import requests

from .api import COOKIES, HEADERS


def _test_path(year, day):
    return f"inputs/{year}/{day:02d}.test"


def _has_content(path):
    return exists(path) and getsize(path) > 0


class _CodeBlocks(HTMLParser):
    """Collect each <pre> block in the puzzle text with the paragraph before it."""

    def __init__(self):
        super().__init__()  # entities like &lt; are decoded automatically
        self.blocks = []  # (text of the paragraph before, text of the block)
        self._in_article = self._in_p = self._in_pre = False
        self._paragraph, self._pre = [], []
        self._last_paragraph = ""

    def handle_starttag(self, tag, attrs):
        if tag == "article" and ("class", "day-desc") in attrs:
            self._in_article = True
        elif self._in_article and tag == "p":
            self._in_p, self._paragraph = True, []
        elif self._in_article and tag == "pre":
            self._in_pre, self._pre = True, []

    def handle_endtag(self, tag):
        if tag == "article":
            self._in_article = False
        elif tag == "p" and self._in_p:
            self._in_p = False
            self._last_paragraph = "".join(self._paragraph)
        elif tag == "pre" and self._in_pre:
            self._in_pre = False
            self.blocks.append((self._last_paragraph, "".join(self._pre)))

    def handle_data(self, data):
        # Tags inside a block (e.g. <em> highlights) are dropped; only text is kept
        if self._in_pre:
            self._pre.append(data)
        elif self._in_p:
            self._paragraph.append(data)


def guess_example(html):
    """Return the likely example input from a puzzle page's HTML, or None."""
    parser = _CodeBlocks()
    parser.feed(html)
    for paragraph, block in parser.blocks:
        if "for example" in paragraph.lower():
            return block
    return parser.blocks[0][1] if parser.blocks else None


def fetch_example(year, day):
    """Download the puzzle page and return its guessed example, or None."""
    url = f"https://adventofcode.com/{year}/day/{day}"
    response = requests.get(url, headers=HEADERS, cookies=COOKIES, timeout=10)
    if not response.ok:
        # Advent of Code answers 500 rather than 401 for a bad session cookie
        hint = ", check session.cookie" if response.status_code == 500 else ""
        raise RuntimeError(f"HTTP {response.status_code} for {url}{hint}")
    return guess_example(response.text)


def save_example(year, day):
    """Save the guessed example to the .test file unless it already has content.

    Returns a message saying what happened.
    """
    path = _test_path(year, day)
    if _has_content(path):
        return f"{path} already has content, delete it to fetch the example again"
    example = fetch_example(year, day)
    if not example:
        return f"No example found on the {year} day {day} page"
    makedirs(dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(example.removesuffix("\n"))  # match the real input, which drops it too
    return f"Saved a guessed example to {path}, check it against the puzzle"


def fill_example(year, day):
    """Hook for run(): fetch the example on the run that first downloads the
    real input, unless the .test file already has content. Never raises, so
    a failed guess can't stop a run."""
    if exists(f"inputs/{year}/{day:02d}") or _has_content(_test_path(year, day)):
        return
    try:
        print(save_example(year, day))
    except Exception as e:
        print(f"Couldn't fetch the example: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python -m src.utils.examples <year> <day>")
    try:
        print(save_example(int(sys.argv[1]), int(sys.argv[2])))
    except Exception as e:
        sys.exit(f"Couldn't fetch the example: {e}")

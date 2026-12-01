from os import makedirs
from os.path import dirname, exists, getsize

import requests


def get_session_id(filename):
    with open(filename) as f:
        return f.read().strip()


def get_url(year, day):
    return f"https://adventofcode.com/{year}/day/{day}/input"

YEAR = 2026
SESSION_ID_FILE = "session.cookie"
SESSION = get_session_id(SESSION_ID_FILE)
HEADERS = {
    "User-Agent": "github.com/hutchinsp01/aoc/"
}
COOKIES = {"session": SESSION}


def get_input(year, day):
    path = f"inputs/{year}/{day:02d}"

    if not exists(path):
        url = get_url(year, day)
        response = requests.get(url, headers=HEADERS, cookies=COOKIES)
        if not response.ok:
            raise RuntimeError(
                f"Request failed\n\tstatus code: {response.status_code}\n\tmessage: {response.content}"
            )
        makedirs(dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(response.text[:-1])

    with open(path, "r") as f:
        return f.read()

def get_test_input(year, day):
    path = f"inputs/{year}/{day:02d}.test"

    if not exists(path) or getsize(path) == 0:
        print(f"WARNING: {path} is missing or empty, skipping the test run")
        return None

    with open(path, "r") as f:
        return f.read()

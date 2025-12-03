from os.path import exists

import requests


def get_session_id(filename):
    with open(filename) as f:
        return f.read().strip()


def get_url(year, day):
    return f"https://adventofcode.com/{year}/day/{day}/input"


SESSION_ID_FILE = "session.cookie"
SESSION = get_session_id(SESSION_ID_FILE)
HEADERS = {
    "User-Agent": "github.com/hutchinsp01/aoc-2025/"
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
        with open(path, "w") as f:
            f.write(response.text[:-1])

    with open(path, "r") as f:
        return f.read()

def get_test_input(year, day):
    path = f"inputs/{year}/{day:02d}.test"

    if not exists(path):
        raise RuntimeError(
            f"Please create a test input file at {path} for day {day:02d}"
        )

    with open(path, "r") as f:
        return f.read()

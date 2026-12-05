"""
Advent of Code 2026
Day 5
Author: Michele
"""

from collections import deque
import os
from datetime import datetime
from aocd import get_data, submit
from utils.advent import *

# Solution here

RULES = {
    "append": lambda s, v: int(f"{s}{v}"),
    "multiply": lambda s, v: int(f"{s*v}"),
    "divide": lambda s, v: int(f"{s//v}"),
    "replace": lambda s, v1, v2: int(f"{s}".replace(str(v1), str(v2))),
    "oct": lambda s: int(f"{s:o}"),
    "bksp": lambda s: int(f"{s//10}"),
}
DISPATCH_TABLE = {
    r"^(\d+)$": "append",
    r"^\*(\d+)$": "multiply",
    r"^/(\d+)$": "divide",
    r"^(\d+)->(\d+)$": "replace",
    r"oct": "oct",
    r"bksp": "bksp",
}

def microwave(inp, max_buttons, digits=None):
    buttons = re.findall(r"\[(.*?)\]", inp)
    start_state = (0, 0)  # current state, number of buttons pressed
    q = deque([start_state])
    visited = set()
    while len(q) > 0:
        state, n_buttons = q.popleft()
        if max_buttons and n_buttons >= max_buttons:
            continue
        for b in buttons:
            for pattern, action in DISPATCH_TABLE.items():
                sex = re.match(pattern, b)
                if sex:
                    vals = sex.groups()
                    new_state = RULES[action](state, *map(int, vals))
                    if new_state not in visited and (digits is None or len(str(new_state)) <= digits):
                        visited.add(new_state)
                        q.append((new_state, n_buttons + 1))

    return sum(visited)


def p1(inp):
    return microwave(inp, 3)


def p2(inp):
    return microwave(inp, None, digits=4)


def process_input(year, day):
    inp = open(0, encoding="utf-8").read()
    # inp = get_data(day=day, year=year)
    print(inp)

    # code
    p_1, p_2 = p1(inp), p2(inp)
    auto_submit(p_1, p_2, year, day)  # only submits when run with ./aoi

    return p_1, p_2


if __name__ == "__main__":

    y = datetime.now().year
    d = 5

    setup(y, d)

    # Process and output result
    print("Solution:", process_input(y, d))

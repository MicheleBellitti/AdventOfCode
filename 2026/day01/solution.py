"""
Advent of Code 2026
Day 1
Author: Michele
"""
import os
from datetime import datetime
from aocd import get_data, submit
from utils.advent import *

# Solution here

def p1(vals: list[int]) -> list[int] | None:
    if not vals or len(vals) < 3:
        return vals
    vals.sort()
    sium = max(vals)
    d = {v: 0 for v in range(sium + 1)}
    for v in vals:
        d[v] += 1
    most_common = sorted(d.items(), key=lambda x: x[1], reverse=True)
    return most_common[0][0] * most_common[1][0] * most_common[2][0]

def p2(vals: list[int]) -> list[int] | None:
    if not vals or len(vals) < 3:
        return vals
    vals.sort()
    sium = max(vals)
    d = {v: 0 for v in range(sium + 1)}
    for v in vals:
        d[v] += 1
    d = {k: v for k, v in d.items() if v > 0}
    most_common = sorted(d.items(), key=lambda x: x[1])
    return most_common[0][0] * most_common[1][0] * most_common[2][0]


def process_input(year, day):
    inp = open(0, encoding='utf-8').read()
    # inp = get_data(day=day, year=year)
    print(inp)
    vals = [int(x) for x in inp.splitlines() if x.strip()]
    
    # code
    sol_1, sol_2 = p1(vals), p2(vals)
    auto_submit(sol_1, sol_2, year, day)  # only submits when run with ./aoi

    return sol_1, sol_2
    
if __name__ == "__main__":
    
    y = datetime.now().year
    d = 1
    
    setup(y, d)
    
    # Process and output result
    print("Solution:", process_input(y, d))


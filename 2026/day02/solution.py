"""
Advent of Code 2026
Day 2
Author: Michele
"""
from collections import Counter
import os
from datetime import datetime
from aocd import get_data, submit
from utils.advent import *

# Solution here

def p1(inp):
    cur, dist = 0, 0
    for c in inp.strip():
        t = "roygbv".index(c)
        dist += (t - cur - 1) % 6 + 1  # da 1 a 6: stesso colore = 6 passi
        cur = t
    return dist


def p2(inp):
    left = Counter("roygbv".index(c) for c in inp.strip())
    cur, dist = 0, 0
    for _ in range(sum(left.values())):
        t = next((cur - k) % 6 for k in range(6) if left[(cur - k) % 6])
        dist += (t - cur - 1) % 6 + 1
        left[t] -= 1
        cur = t
    return dist


def process_input(year, day):
    inp = open(0, encoding='utf-8').read()
    # inp = get_data(day=day, year=year)
    print(inp)
    
    # code
    p_1, p_2 = p1(inp), p2(inp)
    auto_submit(p_1, p_2, year, day)  # only submits when run with ./aoi

    return p_1, p_2
    
if __name__ == "__main__":
    
    y = datetime.now().year
    d = 2
    
    setup(y, d)
    
    # Process and output result
    print("Solution:", process_input(y, d))


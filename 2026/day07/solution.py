"""
Advent of Code 2026
Day 7
Author: Michele
"""
import os
from datetime import datetime
from fractions import Fraction
from aocd import get_data, submit
from utils.advent import *

# Solution here


def gauss(inp):
    pivots = {}
    for line in inp.strip().splitlines():
        w = line.split()
        if w[2] == "at":
            x, y = w[3].split(",")
            eq, val = {w[0]: 1}, [Fraction(x), Fraction(y)]
        elif w[2] == "between":
            eq, val = {w[0]: 2}, [Fraction(0), Fraction(0)]
            eq[w[3]] = eq.get(w[3], 0) - 1
            eq[w[5]] = eq.get(w[5], 0) - 1
        else:
            dx, dy = w[2].split(",")
            eq, val = {w[0]: 1}, [Fraction(dx), Fraction(dy)]
            eq[w[4]] = eq.get(w[4], 0) - 1

        for n in list(eq):
            if n in pivots:
                k = eq[n]
                peq, pval = pivots[n]
                for m, c in peq.items():
                    eq[m] = eq.get(m, 0) - k * c
                    if eq[m] == 0:
                        del eq[m]
                val = [val[0] - k * pval[0], val[1] - k * pval[1]]
        if not eq:
            continue

        n = min(eq)
        k = Fraction(eq[n])
        eq = {m: c / k for m, c in eq.items()}
        val = [val[0] / k, val[1] / k]
        for peq, pval in pivots.values():
            if n in peq:
                k = peq[n]
                for m, c in eq.items():
                    peq[m] = peq.get(m, 0) - k * c
                    if peq[m] == 0:
                        del peq[m]
                pval[0] -= k * val[0]
                pval[1] -= k * val[1]
        pivots[n] = (eq, val)

    return {n: val for n, (eq, val) in pivots.items() if len(eq) == 1}


def p1(inp):
    x, y = gauss(inp)["SHOVEL"]
    return f"{x},{y}"


def p2(inp):
    known = gauss(inp)
    if "X" not in known:
        return None
    x, y = known["X"]
    return f"{x},{y}"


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
    d = 7

    setup(y, d)

    # Process and output result
    print("Solution:", process_input(y, d))

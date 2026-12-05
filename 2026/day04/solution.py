"""
Advent of Code 2026
Day 4
Author: Michele
"""
import os
from datetime import datetime
from aocd import get_data, submit
from utils.advent import *

# Solution here

def minimum_instructions(barcode):
    if not barcode:
        return 0

    known_colors = [
        (index, color)
        for index, color in enumerate(barcode)
        if color != "?"
    ]
    for length in range(1, len(barcode) + 1):
        instructions = {}
        for index, color in known_colors:
            if index < length:
                instructions[index] = color
                continue
            slot = index % length
            previous = instructions.get(slot)
            if previous is not None and previous != color:
                break
            instructions[slot] = color
        else:
            return length

    return len(barcode)


def p1(inp):
    return sum(
        minimum_instructions(barcode)
        for barcode in inp.splitlines()
        if barcode
    )


def p2(inp):
    barcode = "".join(inp.splitlines())
    return minimum_instructions(barcode)
    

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
    d = 4
    
    setup(y, d)
    
    # Process and output result
    print("Solution:", process_input(y, d))


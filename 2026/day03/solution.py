"""
Advent of Code 2026
Day 3
Author: Michele
"""
import os
from datetime import datetime
from aocd import get_data, submit
from utils.advent import *

# Solution here

def p1(inp):
    rows = [row for row in inp.splitlines() if row]
    if not rows:
        return 0

    tree_columns = [
        {column for column, cell in enumerate(row) if cell == "#"}
        for row in rows
    ]
    height = len(rows)
    width = len(rows[0])
    squares = 0

    for top in range(height - 1):
        for left in tree_columns[top]:
            max_side = min(height - top, width - left) - 1
            for side in range(1, max_side + 1):
                right = left + side
                bottom = top + side
                if (
                    right in tree_columns[top]
                    and left in tree_columns[bottom]
                    and right in tree_columns[bottom]
                ):
                    squares += 1
    return squares


def p2(inp):
    trees = {
        (column, row)
        for row, line in enumerate(inp.splitlines())
        for column, cell in enumerate(line)
        if cell == "#"
    }
    points = sorted(trees)
    diagonal_count = 0

    for index, (x1, y1) in enumerate(points):
        for other_index in range(index + 1, len(points)):
            x2, y2 = points[other_index]
            dx = x2 - x1
            dy = y2 - y1

            x3_numerator = x1 + x2 - dy
            y3_numerator = y1 + y2 + dx
            x4_numerator = x1 + x2 + dy
            y4_numerator = y1 + y2 - dx

            if x3_numerator % 2 or y3_numerator % 2:
                continue

            other_corner_1 = (x3_numerator // 2, y3_numerator // 2)
            other_corner_2 = (x4_numerator // 2, y4_numerator // 2)
            if other_corner_1 in trees and other_corner_2 in trees:
                diagonal_count += 1

    return diagonal_count // 2
    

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
    d = 3
    
    setup(y, d)
    
    # Process and output result
    print("Solution:", process_input(y, d))


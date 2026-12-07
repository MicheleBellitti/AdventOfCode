"""
Advent of Code 2026
Day 6
Author: Michele
"""
from collections import deque
import os
from datetime import datetime
from aocd import get_data, submit
from utils.advent import *

# Solution here
def get_graph(inp):
    g = {}
    for line in inp.strip().splitlines():
        a, b = line.split("-")
        neighbors = b.split(",")
        g[a] = g.get(a, []) + neighbors
        for n in neighbors:
            g[n] = g.get(n, []) + [a]
    return g

def bfs(g, sources):
    distances = {k: 0 for k in sources}
    q = deque(sources)
    while q:
        node = q.popleft()
        for neighbor in g[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                q.append(neighbor)
    return distances


def p1(inp):
    g = get_graph(inp)
    distances = bfs(g, [k for k, v in g.items() if len(v) <= 3])
    max_dist = max(distances.values())
    return next(n for n in distances if distances[n] == max_dist)


def p2(inp):    
    A = (47, 30)
    B = (29, 59)
    C = (56, 35)
    g = get_graph(inp)
    n = int(len(g) ** 0.5)
    corners = [k for k, v in g.items() if len(v) == 2]
    
    d1 = bfs(g, [corners[0]])
    c2 = next(c for c in corners if d1[c] == n - 1)
    d2 = bfs(g, [c2])
    
    pos = {}
    for k in g:
        i = (d1[k] + d2[k] - n + 1) // 2
        j = (d1[k] - d2[k] + n - 1) // 2
        pos[k] = (i, j)
    
    # print(pos['1'], pos['2'], pos['3'])
    
    ux, uy = pos['2'][0] - pos['1'][0], pos['2'][1] - pos['1'][1]
    vx, vy = pos['3'][0] - pos['1'][0], pos['3'][1] - pos['1'][1]
    wx, wy = pos['2026'][0] - pos['1'][0], pos['2026'][1] - pos['1'][1]
    
    det = ux * vy - uy * vx
    a = (wx * vy - wy * vx) / det
    b = (ux * wy - uy * wx) / det
    x = A[0] + a * (B[0] - A[0]) + b * (C[0] - A[0])
    y = A[1] + a * (B[1] - A[1]) + b * (C[1] - A[1])
    
    return f"{round(x)},{round(y)}"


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
    d = 6
    
    setup(y, d)
    
    # Process and output result
    print("Solution:", process_input(y, d))


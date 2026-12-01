import os
from datetime import datetime
from aocd import get_data, submit

def create_solution_template(year, day, author="Michele"):
    base_dir = os.getcwd()
    day_dir = f"{base_dir}/{year}/day{str(day).zfill(2)}"
    os.makedirs(day_dir, exist_ok=True)

    solution_template = f"""\"\"\"
Advent of Code {year}
Day {day}
Author: {author}
\"\"\"
import os
from datetime import datetime
from aocd import get_data, submit
from utils.advent import *

# Solution here

def p1(inp):
    pass
def p2(inp):
    pass
    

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
    d = {day}
    
    setup(y, d)
    
    # Process and output result
    print("Solution:", process_input(y, d))

"""

    # Never overwrite existing files: they may hold your solution or input
    files = {"solution.py": solution_template, "in.txt": "", "test.txt": ""}
    for name, content in files.items():
        path = os.path.join(day_dir, name)
        if os.path.exists(path):
            print(f"{path} already exists, left untouched")
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

if __name__ == "__main__":
    year = datetime.now().year
    day = int(input("Enter the day: "))
    create_solution_template(year, day)

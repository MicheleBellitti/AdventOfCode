import requests
import os
import sys
from datetime import datetime

from utils.advent import load_dotenv


# Advent of Code asks automated tools to identify themselves
HEADERS = {"User-Agent": "github.com/MicheleBellitti/AdventOfCode (download_puzzle.py)"}


def download_input(year, day):
    """Download the input into YYYY/dayXX/in.txt. Returns True on success."""
    load_dotenv()
    session_cookie = os.getenv("AOC_SESSION")
    if not session_cookie:
        raise ValueError("Session cookie not set in environment variables")

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    cookies = {"session": session_cookie}
    response = requests.get(url, cookies=cookies, headers=HEADERS, timeout=10)

    if response.status_code != 200:
        print(
            f"Failed to download input for year {year}, day {day}: {response.status_code}"
        )
        return False

    day_dir = f"{os.getcwd()}/{year}/day{str(day).zfill(2)}"
    os.makedirs(day_dir, exist_ok=True)
    with open(f"{day_dir}/in.txt", "w") as file:
        file.write(response.text)
    return True


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        year, day = int(sys.argv[1]), int(sys.argv[2])
    else:
        # get them from the current date
        year, day = datetime.now().year, datetime.now().day
        
    
    download_input(year, day)

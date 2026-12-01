"""
Prepare today's puzzle as soon as it unlocks: download the input and create
the day's folder from the template.

launchd runs it every December morning (see README), but it works by hand too:
    .venv/bin/python daily.py
"""
import os
import sys
import time
from datetime import datetime, timedelta, timezone

from create import create_solution_template
from download_puzzle import download_input

# Puzzles unlock at midnight US Eastern time, which is UTC-5 in December
AOC_TZ = timezone(timedelta(hours=-5))
RETRIES = 3
RETRY_DELAY = 15  # seconds


def log(msg):
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}", flush=True)


def main():
    # create.py and download_puzzle.py write relative to the current directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # launchd starts this a minute early: wait for the unlock
    now = datetime.now(AOC_TZ)
    midnight = (now + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    if midnight - now < timedelta(minutes=5):
        log(f"Waiting {int((midnight - now).total_seconds())}s for the puzzle to unlock")
        time.sleep((midnight - now).total_seconds() + 2)
        now = datetime.now(AOC_TZ)

    year, day = now.year, now.day
    if now.month != 12 or day > 25:
        log("No puzzle today")
        return 0

    in_file = f"{year}/day{day:02d}/in.txt"
    if os.path.exists(in_file) and os.path.getsize(in_file) > 0:
        log(f"{in_file} was already downloaded")
    else:
        for attempt in range(RETRIES):
            if attempt:
                time.sleep(RETRY_DELAY)
            if download_input(year, day):
                log(f"Downloaded {in_file}")
                break
        else:
            log(f"Could not download the input for {year} day {day}")
            return 1

    # After the download, so days without a puzzle don't get an empty folder
    create_solution_template(year, day)
    return 0


if __name__ == "__main__":
    sys.exit(main())

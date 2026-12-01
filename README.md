# Advent of Code

My solutions to the [Advent of Code](https://adventofcode.com/) puzzles, in Python.

## Directory structure

Each year has its own folder, with one folder per day:

```
YYYY/dayXX/
  solution.py   # the solution, reads the input from stdin
  in.txt        # your real puzzle input
  test.txt      # the small example from the puzzle text
```

2022 uses an older layout (`dayN.py`, `input#N.txt`).

## Setup

### 1. Python

You need **Python 3.9 or newer**. On macOS, the system `/usr/bin/python3` works.

### 2. Virtual environment and packages

From the repository root, with [uv](https://docs.astral.sh/uv/):

```bash
uv venv
uv pip install -r requirements.txt
source .venv/bin/activate
```

or with plain Python:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The virtual environment also provides the `python` command that `aoi` and `aot` call. Activate it (`source .venv/bin/activate`) every time you open a new terminal. With uv you can skip activating and prefix commands with `uv run` instead, e.g. `uv run ./aot`. Don't use `uv run pip install`: without a virtual environment it targets uv's own Python, which refuses the install.

### 3. Make `utils` importable

The solutions do `from utils.advent import *` but run from their own folder, so Python must know where the repository is. Run this once, with the virtual environment active:

```bash
echo "$PWD" > "$(python -c 'import site; print(site.getsitepackages()[0])')/aoc-repo.pth"
```

Don't use `pip install -e .`: `setup.py` no longer installs a package, it generates solution templates.

### 4. Session cookie (`AOC_SESSION`)

Downloading inputs and submitting answers needs your Advent of Code session cookie:

1. Log in to https://adventofcode.com.
2. Open the browser dev tools (`Cmd+Option+I`), go to **Application → Cookies** (Chrome) or **Storage → Cookies** (Firefox/Safari) for `https://adventofcode.com`.
3. Copy the value of the `session` cookie.

Put it in a `.env` file at the repository root (it is git-ignored):

```
AOC_SESSION=your_cookie_value
```

`.env` is loaded automatically by `aoi`, `aot`, `download_puzzle.py` and every solution that imports `utils`. Alternatively, add `export AOC_SESSION=...` to your `~/.zshrc`. The cookie expires eventually: if downloads start failing, repeat the steps above.

## Daily workflow

All commands run from the repository root, with the virtual environment active.

1. **Create the day's folder** with the solution template and empty input files:

   ```bash
   python create.py        # asks for the day, never overwrites existing files
   ```

2. **Download your input** into `in.txt`:

   ```bash
   python download_puzzle.py           # today
   python download_puzzle.py 2026 1    # a specific year and day
   ```

3. **Paste the example** from the puzzle text into `test.txt`.

4. **Run today's solution:**

   ```bash
   ./aot    # on test.txt
   ./aoi    # on in.txt, and submits the answers
   ```

   `aoi` and `aot` pick the year and day from today's date, so they only work during the event.

`./aoi` also **submits** the answers through `auto_submit()` in `utils/advent.py`, skipping parts that still return `None`. `./aot` never submits. aocd won't resend an answer it has already sent, or one it already knows is wrong. When an answer is right, it opens the puzzle page in the browser so you can read part 2. Wrong answers lock you out for a while, so check your solution with `./aot` first.

## Automatic download at unlock (macOS)

`daily.py` waits for the puzzle to unlock (midnight US Eastern time, 06:00 in Italy), downloads the input and creates the day's folder from the template. It never overwrites existing files. A launchd job runs it at 05:59 every day of December. To install it, from the repository root:

```bash
sed "s|@REPO@|$PWD|g" aoc-daily.plist > ~/Library/LaunchAgents/com.michelebellitti.aoc-daily.plist
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.michelebellitti.aoc-daily.plist
```

- The output goes to `daily.log`.
- A locked screen is fine. If the Mac is asleep at 05:59, the job runs as soon as it wakes up. If it's off, the run is skipped: launch `python daily.py` by hand.
- To have the input ready at 06:00 even when the Mac is asleep, schedule a daily wake. The job runs under `caffeinate`, so the Mac stays awake until the download is done:

  ```bash
  sudo pmset repeat wake MTWRFSU 05:59:00   # remove it after December: sudo pmset repeat cancel
  ```
- To run it right away: `launchctl kickstart gui/$(id -u)/com.michelebellitti.aoc-daily`
- To remove it:

  ```bash
  launchctl bootout gui/$(id -u)/com.michelebellitti.aoc-daily
  rm ~/Library/LaunchAgents/com.michelebellitti.aoc-daily.plist
  ```

## Running a past day

```bash
cd 2023/day01
python solution.py < in.txt
```

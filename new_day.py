#!/usr/bin/env python3
"""
Create a new day from the latest Day00 template.

    python new_day.py            -> today's day and year
    python new_day.py 4          -> <current year>/Day04/day4.py
    python new_day.py 4 2025     -> 2025/Day04/day4.py

If AOC_SESSION is set (or a .aoc_session file holds the cookie), input.txt is
downloaded. The new solution is opened in VS Code when `code` is on PATH.
"""
import os
import shutil
import subprocess
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = sorted(ROOT.glob("*/Day00/dayx.py"))[-1]

today = date.today()
day = int(sys.argv[1]) if len(sys.argv) > 1 else today.day
year = int(sys.argv[2]) if len(sys.argv) > 2 else today.year

folder = ROOT / str(year) / f"Day{day:02}"
solution = folder / f"day{day}.py"
if solution.exists():
    sys.exit(f"{solution.relative_to(ROOT)} already exists")

folder.mkdir(parents=True, exist_ok=True)
shutil.copy(TEMPLATE, solution)
(folder / "example.txt").touch()
print(f"Created {solution.relative_to(ROOT)}")

session_file = ROOT / ".aoc_session"
session = os.environ.get("AOC_SESSION") or (session_file.read_text().strip() if session_file.exists() else "")
if session:
    req = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": "github.com/fredrikburmester/advent-of-code new_day.py"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            (folder / "input.txt").write_bytes(resp.read())
        print("Downloaded input.txt")
    except Exception as e:  # pylint: disable=broad-except
        print(f"Could not download input: {e}")
        (folder / "input.txt").touch()
else:
    (folder / "input.txt").touch()

if shutil.which("code"):
    subprocess.run(["code", solution, folder / "example.txt"], check=False)

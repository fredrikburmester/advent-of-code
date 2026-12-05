"""
Create a new day from the Day 0 template.

    python new_day.py 4          -> <current year>/Day 4/day4.py
    python new_day.py 4 2025     -> 2025/Day 4/day4.py
"""
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "2026" / "Day 0" / "dayx.py"

day = int(sys.argv[1])
year = sys.argv[2] if len(sys.argv) > 2 else str(date.today().year)

folder = ROOT / year / f"Day {day}"
solution = folder / f"day{day}.py"
if solution.exists():
    sys.exit(f"{solution} already exists")

folder.mkdir(parents=True, exist_ok=True)
shutil.copy(TEMPLATE, solution)
for name in ("input.txt", "example.txt"):
    (folder / name).touch()
print(f"Created {solution.relative_to(ROOT)}")

"""Create a puzzle directory from the day template."""

import argparse
import shutil
from datetime import date
from pathlib import Path

PUZZLES_DIR = Path(__file__).resolve().parent / "puzzles"


def next_day_to_create(
    puzzles_dir: Path = PUZZLES_DIR, today: date | None = None
) -> int:
    """Return the earliest missing day up to today's date in December."""
    if today is None:
        today = date.today()
    if today.month != 12:
        raise ValueError("Automatic day selection is only available in December.")

    last_day = min(today.day, 25)
    for day in range(1, last_day + 1):
        if not (puzzles_dir / f"day{day:02d}").exists():
            return day

    raise ValueError(f"No uncreated puzzle day is available through day {last_day}.")


def create_day(day: int, puzzles_dir: Path = PUZZLES_DIR) -> Path:
    """Create a puzzle directory for the given day."""
    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25.")

    template_dir = puzzles_dir / "dayxx"
    day_dir = puzzles_dir / f"day{day:02d}"
    if day_dir.exists():
        raise FileExistsError(f"{day_dir} already exists.")
    if not template_dir.is_dir():
        raise FileNotFoundError(f"Template directory {template_dir} does not exist.")

    shutil.copytree(template_dir, day_dir)
    replacements = (
        ("# day = 0", f"day = {day}"),
        ("PuzzleX", f"Puzzle{day}"),
        ("TestDayx", f"TestDay{day}"),
        ("Day x", f"Day {day}"),
        ("day x", f"day {day}"),
        ("day = 0", f"day = {day}"),
    )
    for file_path in day_dir.rglob("*.py"):
        content = file_path.read_text(encoding="utf-8")
        for old, new in replacements:
            content = content.replace(old, new)
        file_path.write_text(content, encoding="utf-8")

    return day_dir


def main() -> None:
    """Parse arguments and create the requested puzzle directory."""
    parser = argparse.ArgumentParser(description="Create a new puzzle from dayxx.")
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        help="Day of the Advent calendar (1-25); omit to select automatically in December",
    )
    args = parser.parse_args()

    try:
        day = args.day if args.day is not None else next_day_to_create()
        day_dir = create_day(day)
    except (FileExistsError, FileNotFoundError, ValueError) as error:
        parser.error(str(error))

    print(f"Created {day_dir}.")


if __name__ == "__main__":
    main()

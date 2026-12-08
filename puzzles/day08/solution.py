"""Solution for day 8 of Advent of Code 2026."""

from io import TextIOWrapper
from typing import Any

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


class Puzzle8(Puzzle):
    """
    Solution for day 8 of Advent of Code 2026.
    """

    day = 8

    def parse_input(self, file: TextIOWrapper) -> tuple[str, int, int]:
        lines = [line.split(":")[1].strip() for line in file]
        return (lines[0], int(lines[1]), int(lines[2]))

    def solve_part_one(self, puzzle_input: Any) -> str:
        current = puzzle_input[0]
        N = 0
        while len(current) < puzzle_input[1] + puzzle_input[2]:
            current = current + current[N : N + N + 1][::-1]
            N += 1
        return current[puzzle_input[1] - 1 : puzzle_input[1] + puzzle_input[2] - 1]

    def solve_part_two(self, puzzle_input: Any) -> str:
        return ""


if __name__ == "__main__":
    Puzzle8().print_solutions()

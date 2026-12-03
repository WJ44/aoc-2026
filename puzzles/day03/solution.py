"""Solution for day 3 of Advent of Code 2026."""

from io import TextIOWrapper
from typing import Any

import puzzles
from puzzles.dayxx.solution import PuzzleX

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


class Puzzle3(Puzzle):
    """
    Solution for day 3 of Advent of Code 2025.
    """

    day = 3

    def parse_input(self, file: TextIOWrapper) -> list[list[bool]]:
        puzzle_input = [[c == "#" for c in line.strip()] for line in file]
        return puzzle_input

    def solve_part_one(self, puzzle_input: list[list[bool]]) -> int:
        squares = 0
        for y, line in enumerate(puzzle_input):
            for x, tree in enumerate(line):
                if tree:
                    for size in range(1, min(len(puzzle_input) - y, len(line) - x)):
                        if (
                            line[x + size]
                            and puzzle_input[y + size][x]
                            and puzzle_input[y + size][x + size]
                        ):
                            squares += 1
        return squares

    def solve_part_two(self, puzzle_input: list[list[bool]]) -> int:
        squares = 0
        for y, line in enumerate(puzzle_input):
            for x, tree in enumerate(line):
                if tree:
                    for dx in range(1, min(len(line) - x, len(puzzle_input) - y)):
                        for dy in range(0, min(x + 1, len(puzzle_input) - y - dx)):
                            if (
                                puzzle_input[y + dy][x + dx]
                                and puzzle_input[y + dy + dx][x + dx - dy]
                                and puzzle_input[y + dx][x - dy]
                            ):
                                squares += 1
        return squares


if __name__ == "__main__":
    Puzzle3().print_solutions()

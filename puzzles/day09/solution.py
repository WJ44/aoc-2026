"""Solution for day 9 of Advent of Code 2026."""

from io import TextIOWrapper
from typing import Any

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


def above(x, y, puzzle_input):
    if y < 1:
        return "Can't"
    if puzzle_input[y - 1][x] in {"#", "-", "L", "J"}:
        return "Can't"
    if puzzle_input[y - 1][x] in {"|", "F", "7"}:
        return "Must"
    return "Can"


def below(x, y, puzzle_input):
    if y >= len(puzzle_input) - 1:
        return "Can't"
    if puzzle_input[y + 1][x] in {"#", "-", "F", "7"}:
        return "Can't"
    if puzzle_input[y + 1][x] in {"|", "L", "J"}:
        return "Must"
    return "Can"


def left(x, y, puzzle_input):
    if x < 1:
        return "Can't"
    if puzzle_input[y][x - 1] in {"#", "|", "7", "J"}:
        return "Can't"
    if puzzle_input[y][x - 1] in {"-", "F", "L"}:
        return "Must"
    return "Can"


def right(x, y, puzzle_input):
    if x >= len(puzzle_input[y]) - 1:
        return "Can't"
    if puzzle_input[y][x + 1] in {"#", "|", "F", "L"}:
        return "Can't"
    if puzzle_input[y][x + 1] in {"-", "7", "J"}:
        return "Must"
    return "Can"


class Puzzle9(Puzzle):
    """
    Solution for day 9 of Advent of Code 2026.
    """

    day = 9

    def parse_input(self, file: TextIOWrapper) -> list[list[str]]:
        puzzle_input = [list(line.strip()) for line in file]
        return puzzle_input

    def solve_part_one(self, puzzle_input: list[list[str]]) -> int:
        changed = True
        while changed:
            changed = False
            for y in range(len(puzzle_input)):
                for x in range(len(puzzle_input[y])):
                    if puzzle_input[y][x] == ".":
                        options = {"|", "-", "F", "7", "L", "J"}
                        if above(x, y, puzzle_input) == "Can't":
                            options = options - {"|", "L", "J"}
                        elif above(x, y, puzzle_input) == "Must":
                            options = options - {"-", "F", "7"}
                        if below(x, y, puzzle_input) == "Can't":
                            options = options - {"|", "F", "7"}
                        elif below(x, y, puzzle_input) == "Must":
                            options = options - {"-", "L", "J"}
                        if left(x, y, puzzle_input) == "Can't":
                            options = options - {"-", "7", "J"}
                        elif left(x, y, puzzle_input) == "Must":
                            options = options - {"|", "F", "L"}
                        if right(x, y, puzzle_input) == "Can't":
                            options = options - {"-", "F", "L"}
                        elif right(x, y, puzzle_input) == "Must":
                            options = options - {"|", "7", "J"}
                        if len(options) == 1:
                            puzzle_input[y][x] = options.pop()
                            changed = True
        mapping = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
        total = 0
        for y in range(len(puzzle_input)):
            for x in range(len(puzzle_input[y])):
                if puzzle_input[y][x] in mapping:
                    total += mapping[puzzle_input[y][x]] * (1 + y + x * 1000)

        return total

    def solve_part_two(self, puzzle_input: Any) -> int:
        return 0


if __name__ == "__main__":
    Puzzle9().print_solutions()

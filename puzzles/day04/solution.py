"""Solution for day 4 of Advent of Code 2026."""

from io import TextIOWrapper
from itertools import chain

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


def find_length(barcode: list[str]) -> int:
    for i in range(1, len(barcode) + 1):
        mask = barcode[:i]
        for j in range(0, len(barcode), i):
            if "?" not in mask:
                break
            part: list[str] = barcode[j : j + i]
            for k in range(min(len(mask), len(part))):
                if mask[k] == "?" and part[k] and part[k] != "?":
                    mask[k] = part[k]
        if all(
            x == "?" or x == y for x, y in zip(barcode, mask * (len(barcode) // i + 1))
        ):
            return i
    return 0


class Puzzle4(Puzzle):
    """
    Solution for day 4 of Advent of Code 2026.
    """

    day = 4

    def parse_input(self, file: TextIOWrapper) -> list[list[str]]:
        puzzle_input = [[c for c in line.strip()] for line in file]
        return puzzle_input

    def solve_part_one(self, puzzle_input: list[list[str]]) -> int:
        instructions = 0
        for barcode in puzzle_input:
            instructions += find_length(barcode)
        return instructions

    def solve_part_two(self, puzzle_input: list[list[str]]) -> int:
        barcode: list[str] = list(chain.from_iterable(puzzle_input))
        return find_length(barcode)


if __name__ == "__main__":
    Puzzle4().print_solutions()

"""Solution for day 7 of Advent of Code 2026."""

import re
import sys
from functools import partial
from io import TextIOWrapper

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


def at(x: int, y: int) -> tuple[int, int]:
    return x, y


def difference(dx: int, dy: int, reference: tuple[int, int]) -> tuple[int, int]:
    return reference[0] + dx, reference[1] + dy


def between(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return a[0] + (b[0] - a[0]) // 2, a[1] + (b[1] - a[1]) // 2


def find(instructions, location) -> tuple[int, int]:
    return instructions[location][0](
        *map(partial(find, instructions), instructions[location][1])
    )


class Puzzle7(Puzzle):
    """
    Solution for day 7 of Advent of Code 2026.
    """

    day = 7

    def parse_input(
        self, file: TextIOWrapper
    ) -> dict[str, tuple[partial, tuple[str, ...]]]:
        puzzle_input = {}
        for line in file:
            line = line.strip()
            if match := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
                puzzle_input[match.group(1)] = (
                    partial(at, int(match.group(2)), int(match.group(3))),
                    (),
                )
            elif match := re.fullmatch(
                r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line
            ):
                puzzle_input[match.group(1)] = (
                    partial(difference, int(match.group(2)), int(match.group(3))),
                    (match.group(4),),
                )
            elif match := re.fullmatch(
                r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
            ):
                puzzle_input[match.group(1)] = (
                    partial(between),
                    (match.group(2), match.group(3)),
                )
        return puzzle_input

    def solve_part_one(
        self, puzzle_input: dict[str, tuple[partial, tuple[str]]]
    ) -> tuple[int, int]:
        return find(puzzle_input, "SHOVEL")

    def solve_part_two(
        self, puzzle_input: dict[str, tuple[partial, tuple[str]]]
    ) -> int:

        return 0


if __name__ == "__main__":
    Puzzle7().print_solutions()

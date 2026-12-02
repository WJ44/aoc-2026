"""Solution for day 2 of Advent of Code 2026."""

from io import TextIOWrapper
from math import dist
from typing import Any

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


class Puzzle2(Puzzle):
    """
    Solution for day 2 of Advent of Code 2026.
    """

    day = 2

    def parse_input(self, file: TextIOWrapper) -> list[int]:
        order = "roygbv"
        puzzle_input = [order.index(waypoint) for waypoint in file.read().strip()]
        return puzzle_input

    def solve_part_one(self, puzzle_input: list[int]) -> int:
        distance = 0
        last = 0
        for waypoint in puzzle_input:
            distance = (distance // 6) * 6 + (6 if waypoint <= last else 0) + waypoint
            last = waypoint
        return distance

    def solve_part_two(self, puzzle_input: list[int]) -> int:
        return self.solve_part_one(
            sorted(puzzle_input, key=lambda x: x if x else 6, reverse=True)
        )


if __name__ == "__main__":
    Puzzle2().print_solutions()

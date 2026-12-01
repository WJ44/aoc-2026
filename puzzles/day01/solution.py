"""Solution for day 1 of Advent of Code 2026."""

import operator
from collections import Counter
from functools import reduce
from io import TextIOWrapper
from itertools import product
from typing import Any

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


class Puzzle1(Puzzle):
    """
    Solution for day 1 of Advent of Code 2025.
    """

    day = 1

    def parse_input(self, file: TextIOWrapper) -> Any:
        puzzle_input = [int(line) for line in file]
        return puzzle_input

    def solve_part_one(self, puzzle_input: Any) -> int:
        return reduce(
            lambda result, current: result * current[0],
            Counter(puzzle_input).most_common(3),
            1,
        )

    def solve_part_two(self, puzzle_input: Any) -> int:
        return reduce(
            lambda result, current: result * current[0],
            Counter(puzzle_input).most_common()[:-4:-1],
            1,
        )


if __name__ == "__main__":
    Puzzle1().print_solutions()

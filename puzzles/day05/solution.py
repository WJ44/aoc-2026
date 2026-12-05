"""Solution for day 5 of Advent of Code 2026."""

from io import TextIOWrapper
from itertools import product
from typing import Callable

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


class Puzzle5(Puzzle):
    """
    Solution for day 5 of Advent of Code 2026.
    """

    day = 5

    def parse_input(self, file: TextIOWrapper) -> list[Callable[[int], int]]:
        buttons = [list(button) for button in file.read().split()]
        puzzle_input = []
        for button in buttons:
            match button:
                case ["[", a, "]"]:
                    puzzle_input.append(lambda display, a=a: int(str(display) + a))
                case ["[", "*", a, "]"]:
                    puzzle_input.append(lambda display, a=a: display * int(a))
                case ["[", "/", a, "]"]:
                    puzzle_input.append(lambda display, a=a: display // int(a))
                case ["[", a, "-", ">", b, "]"]:
                    puzzle_input.append(
                        lambda display, a=a, b=b: int(str(object=display).replace(a, b))
                    )
                case ["[", "o", "c", "t", "]"]:
                    puzzle_input.append(lambda display: int(str(oct(display))[2:]))
                case ["[", "b", "k", "s", "p", "]"]:
                    puzzle_input.append(
                        lambda display: 0 if display < 10 else int(str(display)[:-1])
                    )
        return puzzle_input

    def solve_part_one(self, puzzle_input: list[Callable[[int], int]]) -> int:
        numbers = set()
        for presses in product(puzzle_input, repeat=3):
            display = 0
            for press in presses:
                display = press(display)
            numbers.add(display)
        return sum(numbers)

    def solve_part_two(self, puzzle_input: list[Callable[[int], int]]) -> int:
        found = set()
        candidates = {0}
        while candidates:
            candidate = candidates.pop()
            for press in puzzle_input:
                display = press(candidate)
                if display > 9999:
                    display = candidate
                if display not in found:
                    candidates.add(display)
                    found.add(display)
        return sum(found)


if __name__ == "__main__":
    Puzzle5().print_solutions()

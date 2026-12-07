"""Tests for Day 6 solution."""

from puzzles import puzzle
from puzzles.day06.solution import Puzzle6


class TestDay6(puzzle.BasePuzzleTest):
    """Test Day 6: Example test case."""

    day = 6
    expected_part_one = 6
    expected_part_two = (12, 22)

    def setUp(self):
        super().setUp()
        assert isinstance(self.puzzle, Puzzle6)
        self.puzzle.points = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        self.puzzle.light = 7


if __name__ == "__main__":
    import unittest

    unittest.main()

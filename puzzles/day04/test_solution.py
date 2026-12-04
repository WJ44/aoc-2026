"""Tests for Day 4 solution."""

from puzzles import puzzle


class TestDay4(puzzle.BasePuzzleTest):
    """Test Day 4: Example test case."""

    day = 4
    expected_part_one = 16
    expected_part_two = None


class TestDay4Variant1(puzzle.BasePuzzleTest):
    """Test Day 4: Example test case."""

    day = 4
    expected_part_one = 5
    expected_part_two = None
    test_file = "test2.txt"


class TestDay4Variant2(puzzle.BasePuzzleTest):
    """Test Day 4: Example test case."""

    day = 4
    expected_part_one = None
    expected_part_two = 16
    test_file = "test3.txt"


if __name__ == "__main__":
    import unittest

    unittest.main()

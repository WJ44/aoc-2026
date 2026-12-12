"""Tests for Day 9 solution."""

from puzzles import puzzle


class TestDay9(puzzle.BasePuzzleTest):
    """Test Day 9: Example test case."""

    day = 9
    expected_part_one = 290521
    expected_part_two = None


class TestDay9Variant1(puzzle.BasePuzzleTest):
    """Test Day 9: Example test case."""

    day = 9
    expected_part_one = 50104
    expected_part_two = None
    test_file = "test2.txt"


class TestDay9Variant2(puzzle.BasePuzzleTest):
    """Test Day 9: Example test case."""

    day = 9
    expected_part_one = 1853455
    expected_part_two = None
    test_file = "test3.txt"


if __name__ == "__main__":
    import unittest

    unittest.main()

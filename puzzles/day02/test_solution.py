"""Tests for Day 2 solution."""

from puzzles import puzzle


class TestDay2(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = 16
    expected_part_two = None


class TestDay2Variation1(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = 11
    expected_part_two = None
    test_file = "test2.txt"


class TestDay2Variation2(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = 30
    expected_part_two = None
    test_file = "test3.txt"


class TestDay2Variation3(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = 35
    expected_part_two = None
    test_file = "test4.txt"


class TestDay2Variation4(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = None
    expected_part_two = 32
    test_file = "test5.txt"


class TestDay2Variation5(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = None
    expected_part_two = 33
    test_file = "test6.txt"


class TestDay2Variation6(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = None
    expected_part_two = 55
    test_file = "test7.txt"


class TestDay2Variation7(puzzle.BasePuzzleTest):
    """Test Day 2: Example test case."""

    day = 2
    expected_part_one = None
    expected_part_two = 103
    test_file = "test8.txt"


if __name__ == "__main__":
    import unittest

    unittest.main()

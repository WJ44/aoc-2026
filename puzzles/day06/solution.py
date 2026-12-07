"""Solution for day 6 of Advent of Code 2026."""

from collections import defaultdict
from io import TextIOWrapper
from itertools import combinations
from math import sqrt

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from puzzles.puzzle import Puzzle


class Puzzle6(Puzzle):
    """
    Solution for day 6 of Advent of Code 2026.
    """

    day = 6

    points = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    light = 2026

    def parse_input(self, file: TextIOWrapper) -> dict[int, list[int]]:
        puzzle_input = [line.strip().split("-") for line in file]
        puzzle_input = [
            (int(light_a), int(light_b))
            for light_a, lights in puzzle_input
            for light_b in lights.split(",")
        ]
        lights = defaultdict(list)
        for light_a, light_b in puzzle_input:
            lights[light_a].append(light_b)
            lights[light_b].append(light_a)
        return lights

    def solve_part_one(self, puzzle_input: dict[int, list[int]]) -> int:
        corners = []
        for light, connections in puzzle_input.items():
            if len(connections) == 2:
                corners.append(light)
        explored = set(corners)
        for _ in range(int(sqrt(len(puzzle_input)) - 2)):
            neighbours = set()
            for light in explored:
                neighbours.update(puzzle_input[light])
            explored.update(neighbours)
        return (set(puzzle_input) - explored).pop()

    def solve_part_two(self, puzzle_input: dict[int, list[int]]) -> tuple[int, int]:
        corners = []
        for light, connections in puzzle_input.items():
            if len(connections) == 2:
                corners.append(light)
        for corner in corners:
            distances = defaultdict(int)
            explored = {corner}
            for i in range(2 * (int(sqrt(len(puzzle_input))) - 1)):
                neighbours = set()
                for light in explored:
                    neighbours.update(puzzle_input[light])
                for point in self.points:
                    if point in neighbours - explored:
                        distances[point] = i + 1
                explored.update(neighbours)
            for point_a, point_b in combinations(self.points, 2):
                if not (
                    sum(self.points[point_a]) - sum(self.points[point_b])
                    == distances[point_a] - distances[point_b]
                ):
                    break
                bottom_left = corner
            for point_a, point_b in combinations(self.points, 2):
                if not (
                    self.points[point_b][0]
                    - self.points[point_a][0]
                    + self.points[point_a][1]
                    - self.points[point_b][1]
                    == distances[point_a] - distances[point_b]
                ):
                    break
                bottom_right: int = corner
        current = puzzle_input[bottom_left][0]
        coords: dict[int, tuple[int, int]] = {bottom_left: (0, 0), current: (1, 0)}
        for i in range(int(sqrt(len(puzzle_input))) - 2):
            for light in puzzle_input[current]:
                if len(puzzle_input[light]) < 4 and light not in coords:
                    coords[light] = (i + 2, 0)
                    current = light
        flip = bottom_right not in coords
        for i in range(int(sqrt(len(puzzle_input))) - 1):
            print("i", i)
            new_lights = dict()
            for light, (x, y) in coords.items():
                for new_light in puzzle_input[light]:
                    if new_light not in coords:
                        print(light, new_light)
                        new_lights[new_light] = (x, y + 1)
            coords.update(new_lights)
        offset_x = self.points[1][0] - coords[1][0]
        offset_y = self.points[1][1] - coords[1][1]
        answer = (coords[self.light][0] + offset_x, coords[self.light][1] + offset_y)
        return answer if not flip else answer[::-1]


if __name__ == "__main__":
    Puzzle6().print_solutions()

My solutions for Advent of Code 2026 (https://adventofcode.com/).

Includes a helper file for downloading puzzle input.

Create a new day's puzzle files from the template with:

```sh
uv run python create_day.py 4
```

Replace `4` with the day to create. In December, you can omit the argument to
create the earliest missing day that is not later than today's date. The command
will not overwrite an existing day directory.

Run the quality checks with:

```sh
uv run ruff check .
uv run ruff format --check .
uv run ty check
```

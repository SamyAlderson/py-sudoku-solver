# py-sudoku-solver

A Sudoku solver that validates the grid, propagates forced moves and falls back to backtracking, with a text parser and formatter.

A algorithm written in Python — no third-party dependencies, no build magic, just the code and the tests that prove it behaves.

## Highlights

- Validates rows, columns and boxes before solving
- Chooses the most constrained cell first
- Parse and format helpers for 81-character grids

Domain: algorithm. Keywords: `puzzle`, `backtracking`, `sudoku`.

## Layout

```text
.
├── sudoku_solver.py           # implementation
├── demo.py               # runnable example
├── tests/
│   ├── __init__.py
│   └── test_sudoku_solver.py
├── Makefile
├── CHANGELOG.md
└── .github/workflows/ci.yml
```

## Quick start

```python
from sudoku_solver import parse, solve, format_grid

puzzle = parse(
    "530070000600195000098000060800060003400803001700020006"
    "060000280000419005000080079"
)
print(format_grid(solve(puzzle)))
```

## API

| Symbol | Description |
| --- | --- |
| `parse(text)` | Read an 81-character grid into rows of ints. |
| `format_grid(grid)` | Render a grid as nine lines of nine cells. |
| `solve(grid)` | Return the solved grid or raise ValueError. |

## Tests

```bash
make test
```

The suite is plain `unittest` for Python and a self-contained assert harness for C. Both run with zero external services, which keeps the build reproducible on a Raspberry Pi.

## Design notes

Designed for the classic 9x9 Sudoku. Puzzles with several solutions return the first solution found; no attempt is made to count them.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Samy Alderson.

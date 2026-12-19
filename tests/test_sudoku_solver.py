from __future__ import annotations

import unittest

from sudoku_solver import solve, parse, format_grid

PUZZLE = (
    "530070000"
    "600195000"
    "098000060"
    "800060003"
    "400803001"
    "700020006"
    "060000280"
    "000419005"
    "000080079"
)

SOLUTION = (
    "534678912"
    "672195348"
    "198342567"
    "859761423"
    "426853791"
    "713924856"
    "961537284"
    "287419635"
    "345286179"
)


class TestSudokuSolver(unittest.TestCase):
    def test_solves_a_classic_puzzle(self) -> None:
        solved = solve(parse(PUZZLE))
        self.assertEqual(format_grid(solved).replace("\n", ""), SOLUTION)

    def test_parse_and_format_round_trip(self) -> None:
        grid = parse(PUZZLE)
        self.assertEqual(grid[0][:3], [5, 3, 0])
        self.assertEqual(format_grid(grid).replace("\n", ""), PUZZLE.replace("0", "."))
        self.assertEqual(parse("." * 81)[0][0], 0)

    def test_rejects_malformed_input(self) -> None:
        with self.assertRaises(ValueError):
            parse("123")
        with self.assertRaises(ValueError):
            parse("x" * 81)
        with self.assertRaises(ValueError):
            solve([[0] * 9] * 8)
        with self.assertRaises(ValueError):
            solve([[0] * 8] * 9)
        with self.assertRaises(ValueError):
            solve([[10] + [0] * 8] + [[0] * 9] * 8)

    def test_rejects_duplicate_givens(self) -> None:
        grid = [[0] * 9 for _ in range(9)]
        grid[0][0] = 5
        grid[0][1] = 5
        with self.assertRaises(ValueError):
            solve(grid)

    def test_detects_unsolvable_grid(self) -> None:
        grid = [[0] * 9 for _ in range(9)]
        grid[0] = [1, 2, 3, 4, 5, 6, 0, 0, 0]
        grid[1][6] = 7
        grid[2][6] = 8
        grid[3][6] = 9
        # Cell (0, 6) now sees 1-6 in its row and 7-9 in its column: no candidate.
        with self.assertRaises(ValueError):
            solve(grid)

if __name__ == '__main__':
    unittest.main()

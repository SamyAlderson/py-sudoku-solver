from __future__ import annotations

from sudoku_solver import solve, parse, format_grid

def main() -> None:
    puzzle = (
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
    solution = solve(parse(puzzle))
    print(format_grid(solution))


if __name__ == "__main__":
    main()

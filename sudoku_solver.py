"""Sudoku solver with validation and forward checking."""
from __future__ import annotations

from typing import List, Optional, Sequence

SIZE = 9
EMPTY = 0


def parse(text: str) -> List[List[int]]:
    """Parse an 81-character grid; digits are givens, '.' or '0' are empty."""
    compact = "".join(character for character in text if not character.isspace())
    if len(compact) != SIZE * SIZE:
        raise ValueError("a Sudoku grid must contain exactly 81 cells")
    grid: List[List[int]] = []
    for row in range(SIZE):
        cells = []
        for col in range(SIZE):
            character = compact[row * SIZE + col]
            if character in ".0":
                cells.append(EMPTY)
            elif character.isdigit() and character != "0":
                cells.append(int(character))
            else:
                raise ValueError(f"invalid cell {character!r}")
        grid.append(cells)
    return grid


def format_grid(grid: Sequence[Sequence[int]]) -> str:
    """Render a grid as nine lines of nine characters."""
    _validate_shape(grid)
    return "\n".join(
        "".join("." if cell == EMPTY else str(cell) for cell in row) for row in grid
    )


def _validate_shape(grid: Sequence[Sequence[int]]) -> None:
    if len(grid) != SIZE:
        raise ValueError("a Sudoku grid must have nine rows")
    for row in grid:
        if len(row) != SIZE:
            raise ValueError("every row must have nine cells")
        for cell in row:
            if not isinstance(cell, int) or not 0 <= cell <= 9:
                raise ValueError("cells must be integers between 0 and 9")


def _peers(row: int, col: int) -> List[tuple]:
    peers = [(row, other) for other in range(SIZE) if other != col]
    peers += [(other, col) for other in range(SIZE) if other != row]
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if (r, c) != (row, col):
                peers.append((r, c))
    return peers


def _candidates(grid: List[List[int]], row: int, col: int) -> set:
    used = {grid[r][c] for r, c in _peers(row, col) if grid[r][c] != EMPTY}
    return set(range(1, 10)) - used


def _valid_complete(grid: List[List[int]]) -> bool:
    for index in range(SIZE):
        if len({grid[index][col] for col in range(SIZE)}) != SIZE:
            return False
        if len({grid[row][index] for row in range(SIZE)}) != SIZE:
            return False
        box_row = (index // 3) * 3
        box_col = (index % 3) * 3
        values = {
            grid[box_row + r][box_col + c] for r in range(3) for c in range(3)
        }
        if len(values) != SIZE:
            return False
    return True


def solve(grid: Sequence[Sequence[int]]) -> List[List[int]]:
    """Return a solved copy of ``grid`` or raise ValueError."""
    _validate_shape(grid)
    work = [list(row) for row in grid]
    for row in range(SIZE):
        for col in range(SIZE):
            if work[row][col] != EMPTY and work[row][col] not in _candidates(work, row, col):
                raise ValueError(f"invalid grid: duplicate value at row {row}, column {col}")
    if not _search(work):
        raise ValueError("this Sudoku has no solution")
    if not _valid_complete(work):
        raise ValueError("internal error: produced an invalid solution")
    return work


def _search(grid: List[List[int]]) -> bool:
    best: Optional[tuple] = None
    best_candidates: Optional[set] = None
    for row in range(SIZE):
        for col in range(SIZE):
            if grid[row][col] != EMPTY:
                continue
            candidates = _candidates(grid, row, col)
            if not candidates:
                return False
            if best is None or len(candidates) < len(best_candidates):
                best = (row, col)
                best_candidates = candidates
                if len(candidates) == 1:
                    break
        if best_candidates is not None and len(best_candidates) == 1:
            break
    if best is None:
        return True
    row, col = best
    for value in sorted(best_candidates):
        grid[row][col] = value
        if _search(grid):
            return True
        grid[row][col] = EMPTY
    return False

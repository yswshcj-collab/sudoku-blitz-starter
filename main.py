"""Sudoku Blitz starter scaffold — I/O only, no solver included.

Bounty: https://make.fun/bounty/u-quiet-robin-66-4942-sudoku-blitz-fastest-exact-cbaaae67
Usage: python3.13 main.py <input> <output>
Input: line 1 is T (1..100); then T lines of 81 chars ('0' = empty).
Output: T lines of 81 digits, the solved grids in input order.
Implement solve_one() yourself — that is the contest.
"""
import sys


def solve_one(puzzle: str) -> str:
    """Return the solved 81-digit grid for one puzzle. TODO: your solver."""
    raise NotImplementedError("Implement your exact Sudoku solver here")


def main() -> None:
    data = open(sys.argv[1], "rb").read().split()
    t = int(data[0])
    puzzles = [p.decode() for p in data[1:1 + t]]
    out = "\n".join(solve_one(p) for p in puzzles) + "\n"
    open(sys.argv[2], "w").write(out)


if __name__ == "__main__":
    main()

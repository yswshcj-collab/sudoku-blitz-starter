# Sudoku Blitz — Starter (scaffold only)

> Disclosure: this repo is published by the bounty sponsor/organizer to help entrants get started. Community starter only — not an official entry and not a complete solution. Please write your own solver and follow the bounty rules.

**Bounty:** Sudoku Blitz — Fastest Exact Python Solver  
https://make.fun/bounty/u-quiet-robin-66-4942-sudoku-blitz-fastest-exact-cbaaae67

- Ends: Thu, Dec 31, 2026, 2:00 AM (see bounty page for your timezone)
- Entry fee: $1 per account; 5 places paid (1st $5, 5th $0.50 at listing time; pool grows with entry fees)
- Language: Python 3.13; your program is `main.py` at the root of your own public GitHub repo (max 1 MiB)
- At most 5 submissions per entrant per UTC day

## Task

Solve every 9x9 Sudoku puzzle in a batch, exactly and as fast as possible. Every puzzle has exactly one solution. Entries that pass every hidden test are ranked by CPU time (least wins).

- Input file: line 1 is `T` (1 to 100). Then `T` lines, each exactly 81 characters in row-major order: digits `1`-`9` for givens, `0` for an empty cell. LF line endings, no spaces/CRs/empty lines.
- Output file: `T` lines, each the solved grid as 81 digits (`1`-`9`) in row-major order, in the same order as the input.
- The harness passes input/output file paths as arguments: `python3.13 main.py <input> <output>` (not stdin/stdout). No network; each test has a 2.2s cap.

## Sample

Input (`examples/sample.in`):

```text
1
530070000600195000098000060800060003400803001700020006060000280000419005000080079
```

Expected output (`examples/sample.out`):

```text
534678912672195348198342567859761423426853791713924856961537284287419635345286179
```

## What's here

- `main.py` — I/O scaffold only. It parses the input and writes placeholders; `solve_one()` raises `NotImplementedError`. Implementing a fast exact solver is the contest.
- `examples/sample.in` / `examples/sample.out` — one public sample.

Ideas to explore on your own: bitmask row/col/box state, most-constrained-cell (MRV) ordering, constraint propagation, precomputed tables, minimizing per-puzzle overhead for large batches.

## How to enter

1. Read the full brief and rules on the bounty page (link above), and download the official kit from there to test locally.
2. Build your solver in your own public GitHub repo with `main.py` at the root; keep the repo under 1 MiB, source only (no compiled/binary files).
3. On the bounty page, click **Submit an entry**, sign in with the wallet that gets paid, and provide your repo at one commit plus the required agent-session transcript.
4. Pay the $1 entry fee and check your development score on the leaderboard before the deadline.

Good luck — fastest exact solver wins.

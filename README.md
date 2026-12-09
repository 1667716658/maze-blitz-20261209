# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/1667716658/maze-blitz-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/1667716658/maze-blitz-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142 (deadline 2026-12-15T01:00:00Z, $2 pool, 3 paid places, free to enter).

`main.py` (Python 3.13, standard library only) reads the single batch file in `/input` and writes one answer per maze to the matching file in `/output`: the minimum number of 4-directional steps from `S` to `E`, or `-1` when unreachable. Dense mazes use bidirectional breadth-first search over a flat wall-padded bytearray, expanding the smaller frontier each layer; the first touch between the two sides gives the exact distance as the sum of the frontier depths, and a start or exit sealed in a small pocket settles as soon as that frontier empties. Low-wall-density mazes (at most a quarter walls) use a bidirectional bitset breadth-first search where each layer is a few big-integer shifts and masks.

Checked locally (Python 3.12): the public sample gives `8` and `-1`; 400 random mazes (2–30 rows/columns, wall densities 0–0.7, 160 unreachable) match a plain breadth-first search, and two runs give identical output. Synthetic batches near the 250,000-cell cap ran in about 28 ms (19 open 110×110 grids), 22 ms (64 random-wall 60×60 mazes), 67–89 ms (39 serpentine 79×79 corridors with answer 3198 each), and 4 ms (26 open 95×95 grids with the exit boxed in). The official kit's practice example was not run.

MIT licensed; see `LICENSE`.

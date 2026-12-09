"""Fast exact shortest-path solver for batches of grid mazes.

Reads the single batch file in /input and writes one answer per maze to
the matching file in /output: the minimum number of 4-directional steps
from 'S' to 'E', or -1 when 'E' is unreachable.

Method: bidirectional breadth-first search over a flat, wall-padded
bytearray.  Each step expands the smaller frontier by one layer, so open
grids explore two half-radius diamonds instead of one full-radius one,
corridors are walked from both ends, and a maze whose start or exit
sits in a small walled pocket is settled as soon as that side's
frontier empties.  Visited cells are marked in place (1 for the start
side, 2 for the exit side).  The first expansion that touches a cell
marked by the other side gives the exact answer as the sum of the two
frontier depths: that touch exhibits a path of that length, and any
shorter path would already have forced the two visited regions to meet
at an earlier expansion, when the depth sum was smaller.

Low-wall-density mazes (open grids, rooms, caves) instead use a bitset
breadth-first search: the open cells are one big integer, each layer is
a few C-level shifts and masks, and the layer count is the answer.
That wins when the path is short relative to the explored area, while
the bidirectional search handles corridors and dense mazes, where the
path can be thousands of layers long.
"""

import os

_TO_BITS = bytes.maketrans(b".#SE", b"1011")


def _expand(frontier, mark, other, width, grid):
    """Expand one BFS layer.

    Return the next frontier, or None if this layer touches a cell
    visited from the other side.
    """
    nxt = []
    append = nxt.append
    for p in frontier:
        q = p - 1
        v = grid[q]
        if v == 46:  # '.'
            grid[q] = mark
            append(q)
        elif v == other:
            return None
        q = p + 1
        v = grid[q]
        if v == 46:
            grid[q] = mark
            append(q)
        elif v == other:
            return None
        q = p - width
        v = grid[q]
        if v == 46:
            grid[q] = mark
            append(q)
        elif v == other:
            return None
        q = p + width
        v = grid[q]
        if v == 46:
            grid[q] = mark
            append(q)
        elif v == other:
            return None
    return nxt


def _solve_bitset(rows, row_count, col_count):
    mask = 0
    start = target = -1
    for i, row in enumerate(rows):
        s = row.find(83)
        if s >= 0:
            start = i * col_count + s
        e = row.find(69)
        if e >= 0:
            target = i * col_count + e
        mask = (mask << col_count) | int(row.translate(_TO_BITS), 2)
    total = row_count * col_count
    front_a = 1 << (total - 1 - start)
    front_b = 1 << (total - 1 - target)
    visited_a = front_a
    visited_b = front_b
    # Column-edge masks stop left/right shifts wrapping between rows.
    # Cell (r, 0) is bit total-1-r*col_count; cell (r, col_count-1) is
    # bit total-col_count-r*col_count.
    columns = ((1 << total) - 1) // ((1 << col_count) - 1)
    not_first_col = ~(columns << (col_count - 1))
    not_last_col = ~columns
    depth_a = 0
    depth_b = 0
    # Alternating layers: the first touch gives depth_a + depth_b as
    # the exact answer (see module docstring), and a side sealed in a
    # pocket empties after a few layers instead of scanning the grid.
    while front_a and front_b:
        depth_a += 1
        front_a = (
            ((front_a & not_first_col) << 1)
            | ((front_a & not_last_col) >> 1)
            | (front_a << col_count)
            | (front_a >> col_count)
        ) & mask & ~visited_a
        if front_a & visited_b:
            return depth_a + depth_b
        visited_a |= front_a
        if not front_a:
            break
        depth_b += 1
        front_b = (
            ((front_b & not_first_col) << 1)
            | ((front_b & not_last_col) >> 1)
            | (front_b << col_count)
            | (front_b >> col_count)
        ) & mask & ~visited_b
        if front_b & visited_a:
            return depth_a + depth_b
        visited_b |= front_b
    return -1


def _solve_maze(rows, row_count, col_count):
    width = col_count + 2
    wall_row = b"#" * width
    grid = bytearray(wall_row + b"#" + b"##".join(rows) + b"#" + wall_row)
    # Padding adds 2*(row_count+col_count)+4 wall cells; subtract them
    # to get the maze's own wall count for the density choice.
    walls = grid.count(35) - 2 * (row_count + col_count) - 4
    if walls * 4 <= row_count * col_count:
        return _solve_bitset(rows, row_count, col_count)
    start = grid.find(83)  # 'S'
    target = grid.find(69)  # 'E'
    grid[start] = 1
    grid[target] = 2
    front_a = [start]
    front_b = [target]
    depth_a = 0
    depth_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            front_a = _expand(front_a, 1, 2, width, grid)
            if front_a is None:
                return depth_a + depth_b
        else:
            depth_b += 1
            front_b = _expand(front_b, 2, 1, width, grid)
            if front_b is None:
                return depth_a + depth_b
    return -1


def solve(data):
    lines = data.split(b"\n")
    total = int(lines[0])
    answers = []
    idx = 1
    for _ in range(total):
        head = lines[idx].split()
        idx += 1
        row_count = int(head[0])
        col_count = int(head[1])
        rows = lines[idx:idx + row_count]
        idx += row_count
        answers.append(str(_solve_maze(rows, row_count, col_count)))
    return "\n".join(answers) + "\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_name, "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()

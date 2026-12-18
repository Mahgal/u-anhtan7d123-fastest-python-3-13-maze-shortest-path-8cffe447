#!/usr/bin/env python3
"""Fastest Python 3.13 Maze Shortest-Path Solver.

Bidirectional breadth-first search on the raw maze bytes. The newline at
each row end doubles as a wall, so with stride C+1 the four neighbours of
a cell are plain index offsets and a move can never wrap a row edge; one
padding row of newlines above and below keeps every offset in range.
Visited cells are marked in place (1 from S, 2 from E); the smaller
frontier expands each level, so an enclosed exit or a wide-open grid is
settled after touching only a fraction of the cells.
"""
import os
import sys

DOT = 46  # '.'


def read_input() -> bytes:
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        with open(os.path.join("/input", sorted(names)[0]), "rb") as fh:
            return fh.read()
    return sys.stdin.buffer.read()


def write_output(text: str) -> None:
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        stem = sorted(names)[0][:-3]
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


def expand(grid, frontier, mark, other, dist, other_dist, stride):
    """Grow one BFS level. Returns (next_frontier, answer_or_None)."""
    nxt = []
    append = nxt.append
    dot = DOT
    meet = dist + 1 + other_dist
    for cell in frontier:
        nb = cell - stride
        b = grid[nb]
        if b == dot:
            grid[nb] = mark
            append(nb)
        elif b == other:
            return nxt, meet
        nb = cell + stride
        b = grid[nb]
        if b == dot:
            grid[nb] = mark
            append(nb)
        elif b == other:
            return nxt, meet
        nb = cell - 1
        b = grid[nb]
        if b == dot:
            grid[nb] = mark
            append(nb)
        elif b == other:
            return nxt, meet
        nb = cell + 1
        b = grid[nb]
        if b == dot:
            grid[nb] = mark
            append(nb)
        elif b == other:
            return nxt, meet
    return nxt, None


def solve_maze(maze: bytes) -> int:
    nl = maze.find(b"\n")
    cols = nl if nl >= 0 else len(maze)
    stride = cols + 1
    pad = b"\n" * stride
    grid = bytearray(pad + maze + b"\n" + pad)
    start = grid.find(83)  # 'S'
    goal = grid.find(69)   # 'E'
    grid[start] = 1
    grid[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            front_a, ans = expand(grid, front_a, 1, 2, dist_a, dist_b, stride)
            if ans is not None:
                return ans
            dist_a += 1
        else:
            front_b, ans = expand(grid, front_b, 2, 1, dist_b, dist_a, stride)
            if ans is not None:
                return ans
            dist_b += 1
    return -1


def main() -> None:
    data = read_input().strip(b"\n")
    if not data:
        write_output("")
        return
    answers = [str(solve_maze(maze)) for maze in data.split(b"\n\n")]
    write_output("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()

"""Fastest-path solver for 64-Maze Blitz (make.fun).

Reads one batch of mazes from /input/<id>.in and writes the shortest
4-directional step count from 'S' to 'E' per maze (or -1) to
/output/<id>.out. If /input holds no .in file, reads stdin and prints
the answers to stdout instead (sample-check fallback only).

Method: layer-by-layer BFS over a flat grid padded with walls, so no
bounds checks are needed. Visited cells are marked by overwriting the
grid cell with '#', so the hot path needs only one array lookup per
neighbour. Standard library only, Python 3.13.
"""

import os
import sys

WALL = 35  # ord('#')


def bfs(grid, start, end, w):
    """Shortest S->E steps on flat padded grid, or -1."""
    g = grid
    wall = 35  # ord('#')
    g[start] = wall
    cur = [start]
    nxt = []
    d = 0
    while cur:
        d += 1
        ap = nxt.append
        for cell in cur:
            m = cell - w
            if g[m] != wall:
                if m == end:
                    return d
                g[m] = wall
                ap(m)
            m = cell + w
            if g[m] != wall:
                if m == end:
                    return d
                g[m] = wall
                ap(m)
            m = cell - 1
            if g[m] != wall:
                if m == end:
                    return d
                g[m] = wall
                ap(m)
            m = cell + 1
            if g[m] != wall:
                if m == end:
                    return d
                g[m] = wall
                ap(m)
        cur, nxt = nxt, cur
        nxt.clear()
    return -1


def solve(data):
    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    ap = out.append
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        w = c + 2
        n = (r + 2) * w
        grid = bytearray(b'#') * n
        start = end = -1
        for row in range(r):
            line = toks[i]
            i += 1
            off = (row + 1) * w + 1
            grid[off:off + c] = line
            s = line.find(83)  # 'S'
            if s >= 0:
                start = off + s
            e = line.find(69)  # 'E'
            if e >= 0:
                end = off + e
        ap(bfs(grid, start, end, w))
    return out


def main():
    in_file = None
    try:
        for name in os.listdir('/input'):
            if name.endswith('.in'):
                in_file = name
                break
    except OSError:
        pass
    if in_file is not None:
        with open('/input/' + in_file, 'rb') as f:
            data = f.read()
        answers = solve(data)
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + in_file[:-3] + '.out', 'wb') as f:
            f.write(('\n'.join(map(str, answers)) + '\n').encode())
    else:
        answers = solve(sys.stdin.buffer.read())
        sys.stdout.write('\n'.join(map(str, answers)) + '\n')


main()

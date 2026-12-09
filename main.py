#!/usr/bin/env python3
"""Fast BFS maze solver for make.fun '64-Maze Blitz'.

Reads a batch of mazes from /input/<id>.in and writes one answer per maze
(minimum 4-directional steps from S to E, or -1) to /output/<id>.out.
Dev-only fallback: if /input holds no .in file, read stdin and print to stdout.
"""
import os
import sys

WALL = 35  # ord('#')


def solve(data):
    toks = data.split()
    n = len(toks)
    i = 0
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        w = c + 2
        h = r + 2
        grid = bytearray(b'#' * (w * h))
        base = w + 1
        for row in range(r):
            grid[base + row * w: base + row * w + c] = toks[i]
            i += 1
        s = grid.find(b'S')
        e = grid.find(b'E')
        if s < 0 or e < 0:
            out.append('-1')
            continue
        # Bidirectional BFS: two frontiers (S-side, E-side) expand one
        # level per turn, alternating, each on a plain list used as a
        # queue with a head index (faster than collections.deque here).
        # A whole level is scanned and the smallest meeting distance
        # wins; the first level that meets is optimal, because both
        # frontiers expand strictly in order of distance from source.
        ds = [-1] * (w * h)
        de = [-1] * (w * h)
        ds[s] = 0
        de[e] = 0
        qs = [s]
        qe = [e]
        hs = 0
        he = 0
        g = grid
        ans = -1
        while hs < len(qs) and he < len(qe):
            best = -1
            end = len(qs)
            while hs < end:
                u = qs[hs]
                hs += 1
                du = ds[u] + 1
                v = u - 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        if best < 0 or du + de[v] < best:
                            best = du + de[v]
                    else:
                        ds[v] = du
                        qs.append(v)
                v = u + 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        if best < 0 or du + de[v] < best:
                            best = du + de[v]
                    else:
                        ds[v] = du
                        qs.append(v)
                v = u - w
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        if best < 0 or du + de[v] < best:
                            best = du + de[v]
                    else:
                        ds[v] = du
                        qs.append(v)
                v = u + w
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        if best < 0 or du + de[v] < best:
                            best = du + de[v]
                    else:
                        ds[v] = du
                        qs.append(v)
            if best >= 0:
                ans = best
                break
            best = -1
            end = len(qe)
            while he < end:
                u = qe[he]
                he += 1
                du = de[u] + 1
                v = u - 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        if best < 0 or du + ds[v] < best:
                            best = du + ds[v]
                    else:
                        de[v] = du
                        qe.append(v)
                v = u + 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        if best < 0 or du + ds[v] < best:
                            best = du + ds[v]
                    else:
                        de[v] = du
                        qe.append(v)
                v = u - w
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        if best < 0 or du + ds[v] < best:
                            best = du + ds[v]
                    else:
                        de[v] = du
                        qe.append(v)
                v = u + w
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        if best < 0 or du + ds[v] < best:
                            best = du + ds[v]
                    else:
                        de[v] = du
                        qe.append(v)
            if best >= 0:
                ans = best
                break
        out.append(str(ans))
    return ('\n'.join(out) + '\n').encode()


def main():
    in_dir = '/input'
    in_file = None
    try:
        for name in os.listdir(in_dir):
            if name.endswith('.in'):
                in_file = os.path.join(in_dir, name)
                break
    except OSError:
        in_file = None
    if in_file is not None:
        with open(in_file, 'rb') as f:
            data = f.read()
        result = solve(data)
        out_dir = '/output'
        os.makedirs(out_dir, exist_ok=True)
        out_name = os.path.basename(in_file)[:-3] + '.out'
        with open(os.path.join(out_dir, out_name), 'wb') as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()

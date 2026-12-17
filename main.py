"""Exact minimum vertex cover sizes for a batch of undirected graphs.

Reads /input/<id>.in files (falling back to stdin) and writes one integer
per graph to /output/<id>.out. Input: T, then per graph "N M" and M edges.
Method: component split, degree-0/1 kernel reductions, then branch on an
edge endpoint with a maximal-matching lower bound.
"""

import glob
import os
import sys


def matching_bound(adj, alive):
    """Size of a greedy maximal matching among alive vertices (lower bound)."""
    used = 0
    count = 0
    m = alive
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        m ^= lsb
        if used & lsb:
            continue
        nbrs = adj[v] & alive & ~used
        if nbrs:
            u = (nbrs & -nbrs).bit_length() - 1
            used |= (1 << v) | (1 << u)
            count += 1
    return count


def cover_size(adj, alive):
    """Exact minimum vertex cover size of the subgraph induced by alive."""
    # Kernel: drop isolated vertices; a leaf forces its neighbour in.
    forced = 0
    while True:
        changed = False
        m = alive
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            if not (alive & lsb):
                continue
            nbrs = adj[v] & alive
            if not nbrs:
                alive ^= lsb
                changed = True
            elif nbrs & (nbrs - 1) == 0:
                u = nbrs.bit_length() - 1
                forced += 1
                alive &= ~(1 << u)
                changed = True
        if not changed:
            break
    if not alive:
        return forced
    # Split into connected components and solve each separately.
    total = forced
    rest = alive
    while rest:
        seed = rest & -rest
        comp = 0
        stack = seed
        while stack:
            lsb = stack & -stack
            stack ^= lsb
            if comp & lsb:
                continue
            comp |= lsb
            stack |= adj[lsb.bit_length() - 1] & rest & ~comp
        rest &= ~comp
        total += branch(adj, comp)
    return total


def branch(adj, alive):
    """Branch-and-bound on one connected component (min degree >= 2)."""
    best = [bin(alive).count("1")]

    def rec(alive, taken):
        # Strip isolated vertices: they never need to be in the cover.
        m = alive
        while m:
            lsb = m & -m
            m ^= lsb
            if not (adj[lsb.bit_length() - 1] & alive):
                alive ^= lsb
        if taken >= best[0]:
            return
        if not alive:
            best[0] = taken
            return
        if taken + matching_bound(adj, alive) >= best[0]:
            return
        # Pick a maximum-degree vertex v; branch: take v, or take all
        # neighbours of v (v excluded).
        v, deg = -1, -1
        m = alive
        while m:
            lsb = m & -m
            m ^= lsb
            d = bin(adj[lsb.bit_length() - 1] & alive).count("1")
            if d > deg:
                v, deg = lsb.bit_length() - 1, d
        nbrs = adj[v] & alive
        rec(alive & ~(1 << v), taken + 1)
        rec(alive & ~nbrs & ~(1 << v), taken + deg)

    rec(alive, 0)
    return best[0]


def solve_text(text):
    data = list(map(int, text.split()))
    if not data:
        return ""
    pos = 0
    t = data[pos]
    pos += 1
    out = []
    for _ in range(t):
        n, m = data[pos], data[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u, v = data[pos], data[pos + 1]
            pos += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(cover_size(adj, (1 << n) - 1)))
    return "\n".join(out) + "\n"


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path, encoding="utf-8") as fh:
                result = solve_text(fh.read())
            name = os.path.basename(path)[:-3] + ".out"
            with open(os.path.join("/output", name), "w", encoding="utf-8") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()

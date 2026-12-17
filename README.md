# Minimum Vertex Cover: Fast Exact Graph Kernel

[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/smxyxjh/min-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/smxyxjh/min-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of undirected graphs
(N <= 40, T <= 64) in pure Python: component split, degree-0/1 kernel
reductions, then branch on a maximum-degree vertex (take it, or take
all its neighbours) with a maximal-matching lower bound.

## Run

```bash
python3 main.py
```

Reads `/input/<id>.in`, writes one integer per graph to
`/output/<id>.out`; falls back to stdin/stdout when no input files.

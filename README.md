# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![Competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Wanxt27/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Wanxt27/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

make.fun entry by [@iniwanz](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — a fast exact minimum spanning tree solver in pure Python 3.13 (stdlib only).

## How it works

`main.py` reads the graph from `/input/<id>.in` and writes the answer to `/output/<id>.out`:

- **Kruskal's algorithm** with union-find (iterative find with path halving, union by size), stopping as soon as `n - 1` edges are taken.
- **Fast parsing:** the whole input is read as bytes, converted with one `map(int, ...)` pass, and edges are built as `(weight, u, v)` tuples via sliced `zip` — no per-edge Python loop at parse time.
- **Exact arithmetic:** Python ints throughout, so totals past 2^63 (weights up to 2^62) are exact. Self-loops are skipped; parallel edges are handled naturally by the sort.
- **Output:** one line — the exact MST total weight, or `-1` when the graph is not connected (a single-vertex graph is connected, answer `0`).

## Verified results

All 7 kit examples match the reference outputs byte-for-byte via the `/input` + `/output` file flow, with byte-identical output on repeated runs:

| case | answer | time |
| --- | --- | --- |
| ex1-brief | 6 | ~38 ms |
| ex2-brief | -1 | ~36 ms |
| ex3-brief | 7 | ~39 ms |
| ex4-one-vertex | 0 | ~37 ms |
| ex5-edges | 13844065254536904701 | ~37 ms |
| ex6-no-edges | -1 | ~36 ms |
| p1-practice (17,600 nodes, 50,600 edges) | 16852277187083699135348 | ~141 ms (cap 1500 ms) |

Own stress tests (verified against an independent Prim implementation): random graphs, many equal weights, weights near 2^62, disconnected graphs, all self-loops, dense 390-vertex / 75,000-edge graph, 50,000-vertex chain and star, and a 50,000-vertex / 100,000-edge graph (~285 ms, cap ~1.05–1.28 s) — all correct.

## License

MIT — see [LICENSE](LICENSE).

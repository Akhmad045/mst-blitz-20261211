[![Bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Akhmad045/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Akhmad045/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# MST Blitz — Fastest Exact Solver

Exact minimum-spanning-tree solver in pure Python 3.13 stdlib, written for
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

Referral code: `4g7knchf`

## How it works

Kruskal's algorithm, tuned for CPU time: the whole input is split and
converted with C-level `map(int, ...)`, edges are built as `(weight, u, v)`
tuples with C-level `zip` over strided slices (no Python loop), sorted with
Timsort, then scanned once with an inlined iterative union-find (path
halving + union by size) that stops as soon as `n - 1` edges are taken.
Exact big integers throughout — no floats, so weights up to `2^62 - 1` and
totals past `2^63` stay exact. Loops are rejected by the union-find, `n = 1`
answers `0`, and any disconnected graph answers `-1`.

## Run

The grader mounts one test at `/input/<id>.in`; the program writes the
answer to `/output/<id>.out`:

```sh
python3 main.py
```

Practice test (17,600 vertices / 50,600 edges): ~0.13 s wall on this VM,
all 7 public examples pass byte-exactly. Self-generated stress graphs at the
rules' limits (50,000 vertices / 100,000 edges): ~0.29 s worst case — dense,
long-chain, star, repeated-weight and disconnected shapes all pass, and a
600-case differential test against an independent Prim reference agrees on
every answer.

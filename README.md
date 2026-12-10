# Tiny LIS — Shortest Python Subsequence Solver Wins

[![Make.fun](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Namskuy/tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Namskuy/tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Bismillah. Entry for the Make.fun bounty
["Tiny LIS: Shortest Python Subsequence Solver Wins"](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817).
Python 3.13, stdlib only, no network. Reads the single test file from
`/input/<id>.in` (or `MAKEFUN_INPUT_DIR`), writes one LIS length per case
to `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`).

## Solution

`main.py` — **324 bytes**, O(n log n) LIS via `bisect_left` (strictly
increasing: equal values never both count). Golfed: `from bisect import*`,
slice-assign `d[j:j+1]=[v]` merges append/replace, iterator consumption
with `next()`.

## Verify

- Kit public examples: 3/3 byte-exact, run twice, byte-identical
  (grader-sim, read-only copy, uid 65534, bare env, Python 3.13.18).
- Differential vs an independent O(n log n) reference: 300/300 random
  inputs (2,580 cases, 8,015,810 numbers), 0 mismatches; worst wall
  0.11 s against the 4 s cap. Edges covered: T=1 and T=50, N=1,
  all-equal, strictly decreasing/increasing 50k, negatives, int32
  extremes, narrow 0..999 with repeats, sawtooth, sorted-with-repeats.

No Antigravity verdict exists for this entry (quota exhausted until
~14 Dec 2026); judged against the brief + winner playbook only.
Gemini / GLM / Dahl not used.

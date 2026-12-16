[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Nghyuu/road-networks-entry-2/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Nghyuu/road-networks-entry-2/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks: Fastest Python Shortest Paths

Multi-source Dijkstra in pure-stdlib Python 3.13. Reads every
`/input/<id>.in` (override with `MAKEFUN_INPUT_DIR`) and writes
`/output/<id>.out` (override with `MAKEFUN_OUTPUT_DIR`), one
`reachable_count sum_of_distances` line per map.

Design: streaming `map(int, data.split())` parse consumed via
`itertools.islice` triples (no materialized int list), packed-integer
heap entries `(dist << 13) | node`, lean `(weight, node)` adjacency
tuples — a `[None] * (n+1)` table for sparse maps, list-of-lists for
dense ones — and reachable count / distance sum accumulated as each
node settles, so there is no final scan.

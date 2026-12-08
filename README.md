[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jajal-byte/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jajal-byte/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# Knapsack Blitz Solver

An exact 0/1 knapsack solver in pure Python 3.13 (standard library only), built for make.fun's 0/1 Knapsack Blitz bounty. For every case it picks the fastest exact method for that case's shape:

- **All-fit shortcut** — if every usable item fits, the answer is the total value.
- **Capacity DP** — dynamic programming over capacities when n × W is small.
- **Value DP** — dynamic programming over total value (minimum weight per value) when n × total value is small.
- **Meet in the middle** — split enumeration with binary search when n ≤ 30.

The program reads the batch from `/input/<id>.in` and writes one exact optimal value per case to `/output/<id>.out`. It is fully deterministic: no randomness, no clocks, no network.

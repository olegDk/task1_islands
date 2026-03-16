# Counting Islands

## Task
Given an MxN binary matrix (1 = island, 0 = ocean), count the number of islands. Islands are connected components of 1s using 4-directional connectivity (up, down, left, right).

## Solution
BFS traversal over the grid. For each unvisited land cell, start a BFS to mark all connected land cells as visited and increment the island counter.

**Time complexity:** O(M×N)
**Space complexity:** O(M×N)

## Usage
```bash
echo "3 3
0 1 0
0 0 0
0 1 1" | python3 solution.py
```

Input format: first line is `M N`, followed by M rows of N space-separated values.

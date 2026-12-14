# Final

## Introduction

This repository contains my solutions for the CS526 Final Exam. The three problems cover dynamic programming on a directed acyclic graph, a greedy simulation optimized with a max-heap, and finding a minimum spanning tree using Kruskal's algorithm. Problem 1 (`ski.py`) finds the longest strictly decreasing path down a grid of altitudes. Problem 2 (`flood.py`) simulates dam cracks appearing and growing over time to check if all of them can be fixed before the village floods. Problem 3 (`park.py`) uses a custom union-find structure to find the cheapest set of trails that connects every site in a park.

---

## Algorithm

### Problem 1: The Longest Ski Run

The program reads an $m \times n$ grid of altitude values (from either a file argument or `stdin`) and prints the length of the longest strictly downhill path, measured in steps (number of cells visited minus one).

**Turning the mountain into a graph and processing order:**

- **Graph representation:** Every cell $(r, c)$ in the grid can be treated as a vertex in a graph. Since you can only ski from a cell to one of its 8 adjacent neighbors (horizontal, vertical, or diagonal) if that neighbor has a strictly lower altitude, every valid move corresponds to a directed edge from a higher cell to a lower cell. Because altitudes must strictly decrease along every edge, it is impossible to ever loop back to an already-visited cell, which makes the entire mountain a directed acyclic graph.

- **Order of processing:** Because the graph is directed acyclic, we can use dynamic programming once the vertices are in topological order. Instead of building an adjacency list and running a separate topological sort, we can simply collect all $m \times n$ cells as `(altitude, row, col)` tuples and sort them in **ascending order of altitude** (from lowest to highest).

- **Dynamic programming:** Let `dp[r][c]` be the longest ski run (in steps) starting at cell $(r, c)$. When we process cells from lowest altitude to highest, by the time we reach cell $(r, c)$, all of its strictly lower neighbors have already been processed and have their final `dp` values computed. We check all 8 neighbors $(nr, nc)$ that satisfy `grid[nr][nc] < grid[r][c]` and set:

                              dp[r][c] = max(dp[nr][nc] + 1) across all valid lower neighbors (nr, nc)

  If a cell has no lower neighbors (like a local minimum or a flat grid), `dp[r][c]` stays `0`. The final answer is the maximum value across the entire `dp` table.

- **Complexity:** Sorting $N = m \cdot n$ cells takes $O(N \log N)$ time, and scanning up to 8 neighbors per cell takes $O(N)$ time, giving an overall runtime of $O(mn \log(mn))$ and $O(mn)$ space.

### Problem 2: Save the Village from Flooding

The program simulates cracks appearing in a dam over discrete time units and determines either the exact time unit and water level when flooding occurs (`FLOOD`) or the highest water level reached if all cracks are repaired safely (`SAFE`).

**Which crack to fix and why it minimizes flooding:**

- **Greedy choice:** At each time unit $t$, after all new cracks for time $t$ arrive, we fix the **single largest unfixed crack currently available**.

- **Why this gives the least flooding:** At the end of every time unit, every remaining unfixed crack grows by `+1` regardless of which crack was fixed. That means all active cracks grow at the exact same rate of 1 unit per time step. Choosing the largest available crack removes the maximum possible amount of incoming water during the current step $t$, and also saves that same maximum amount on every future step until that crack would otherwise have been fixed. Fixing a smaller crack instead would let more water enter right now without reducing future growth any faster, so greedily picking the maximum size is always optimal.

**Time optimizations for large input files (\~1,000,000 cracks):**

- **Offset-adjusted max-heap:** Updating the size of every unfixed crack in a list or heap by `+1` at the end of every time step would take $O(n)$ per step ($O(n^2)$ overall), which is too slow for `flood_8.txt`, `flood_9.txt`, and `flood_10.txt`. Instead, when a crack of `initial_size` arrives at `arrival_time`, we push `-(initial_size - arrival_time)` into Python's `heapq` min-heap (simulating a max-heap). At any later time $t$, that crack's actual current size is simply `(-stored_value) + t`. Since adding $t$ shifts every active crack by the exact same amount, the relative order in the heap never changes, and we never have to update existing heap entries.

- **Running sum (`active_sum`):** Rather than summing all unfixed cracks from scratch each step, we maintain `active_sum`—the total water flow of all currently active cracks. We add `initial_size` when a crack arrives, subtract `largest_size` when one is fixed, and add `len(heap)` at the end of the step to account for all remaining cracks growing by `1`.

- **Skipping idle time gaps:** When the heap is empty (no unfixed cracks remain), and the next crack in the input does not arrive until some future time `next_t > t`, we don't step through the empty time units one by one. Instead, we jump straight to `t = next_t` and subtract `gap * drain` from the water level (clamped at `0`) in $O(1)$ time.

- **Complexity:** Each of the $n$ cracks is pushed and popped from the heap at most once, so the entire simulation runs in $O(n \log n)$ time and $O(n)$ space.

### Problem 3: Paving the Park Trails Using Kruskal's Algorithm

The program reads the park site names and potential trails with their costs, and outputs the trails chosen by Kruskal's algorithm along with the total cost (or `Cannot connect all sites` if the graph is disconnected).

**Union-Find structure and cycle detection:**

- **Data structure:** The custom `UnionFind` class stores two dictionaries keyed by site name: `parent` (initially mapping every site to itself, making each site its own tree root) and `rank` (initially `0` for every site to track approximate tree height).

- **Finding roots (`find`):** `find(x)` follows `parent` pointers until it reaches the root of `x`'s set. Along the way, it applies **path compression** (`self.parent[x] = self.find(self.parent[x])`), attaching visited nodes directly to the root so future lookups are nearly $O(1)$.

- **Cycle detection (`union`):** Before adding a trail between sites `u` and `v`, we call `uf.union(u, v)`, which looks up `root_x = find(u)` and `root_y = find(v)`. If `root_x == root_y`, both sites are already in the same connected component, meaning a path already exists between them and adding this trail would create a cycle—so `union` returns `False` and the trail is skipped (this also automatically ignores self-loops where `u == v` and more expensive duplicate trails between the same pair). If the roots differ, `union` attaches the shorter tree under the taller tree using **union by rank** and returns `True`.

**Heart of the algorithm (`kruskal_mst`):**

- If there is 0 or 1 site, no trails are needed, and the total cost is `0`.

- All candidate trails are sorted in non-decreasing order of cost using Python's built-in `sorted()`. Because Timsort is stable, trails with equal cost stay in the exact order they appeared in the input file.

- We iterate through the sorted trails and call `uf.union(u, v)` on each one. Whenever it returns `True`, we record the trail and add its cost to `total_cost`.

- As soon as `len(chosen) == num_sites - 1`, all sites are connected into a single spanning tree, and the loop terminates early. If the loop finishes with fewer than `num_sites - 1` trails, the park cannot be fully connected and the program prints `Cannot connect all sites`.

- **Complexity:** Sorting $E$ trails takes $O(E \log E)$ time, and the union-find operations take $O(E \alpha(V))$ time, giving $O(E \log E)$ overall runtime.

---

## Interesting Aspects

- **Sorting as a Topological Sort:** In Problem 1, sorting the grid cells by altitude replaces an explicit graph construction and topological sort. Because edges strictly decrease in altitude, ascending order guarantees every downhill dependency is solved before it is needed.
- **Invariant Offset Trick in a Heap:** In Problem 2, storing `initial_size - arrival_time` avoids touching $O(n)$ heap elements every time unit. Combined with `active_sum` and skipping empty gaps between crack arrivals, input files with nearly 1,000,000 cracks finish in under a second.
- **Stable Sorting & Early Exit in Kruskal's:** Using Python's stable `sorted()` naturally satisfies the tie-breaking rule without extra comparator logic, and stopping as soon as $V - 1$ edges are accepted avoids checking remaining expensive edges once the park is connected.

---

## How to Run

### Problem 1: The Longest Ski Run

Run the script against the test input files:

```bash
python3 ski.py < problem1_res/ski_input1.txt
```

```bash
python3 ski.py < problem1_res/ski_input2.txt
```

```bash
python3 ski.py < problem1_res/ski_input3.txt
```

```bash
python3 ski.py < problem1_res/ski_input4.txt
```

```bash
python3 ski.py < problem1_res/ski_input5.txt
```

```bash
python3 ski.py < problem1_res/ski_input6.txt
```

```bash
python3 ski.py < problem1_res/ski_input7.txt
```

```bash
python3 ski.py < problem1_res/ski_input8.txt
```

### Problem 2: Save the Village from Flooding

Run the script against the test input files:

```bash
python3 flood.py < problem2_res/flood_input1.txt
```

```bash
python3 flood.py < problem2_res/flood_input2.txt
```

```bash
python3 flood.py < problem2_res/flood_input3.txt
```

```bash
python3 flood.py < problem2_res/flood_input4.txt
```

```bash
python3 flood.py < problem2_res/flood_input5.txt
```

```bash
python3 flood.py < problem2_res/flood_input6.txt
```

```bash
python3 flood.py < problem2_res/flood_input7.txt
```

```bash
python3 flood.py < problem2_res/flood_input8.txt
```

```bash
python3 flood.py < problem2_res/flood_input9.txt
```

```bash
python3 flood.py < problem2_res/flood_input10.txt
```

```bash
python3 flood.py < problem2_res/flood_input11.txt
```

```bash
python3 flood.py < problem2_res/flood_input12.txt
```

### Problem 3: Paving the Park Trails Using Kruskal's Algorithm

Run the script against the test input files:

```bash
park.py < problem3_res/park_input1.txt
```

```bash
park.py < problem3_res/park_input2.txt
```

```bash
park.py < problem3_res/park_input3.txt
```

```bash
park.py < problem3_res/park_input4.txt
```

```bash
park.py < problem3_res/park_input5.txt
```

```bash
park.py < problem3_res/park_input6.txt
```

```bash
park.py < problem3_res/park_input7.txt
```

```bash
park.py < problem3_res/park_input8.txt
```

Note: I couldn't download some of the test files from Blackboard like `flood_8.txt` and `ski_input8.txt`, so I didn't test those ones.

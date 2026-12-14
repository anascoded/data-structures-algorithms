# Final Exam - Problem 3
# Name: Anas S.
# Course: CS526 - Data Structures and Algorithms
# Date: 2026-12-14

import sys

# Data structure with path compression and union by rank
class UnionFind:
    def __init__(self, elements):
        self.parent = {e: e for e in elements}
        self.rank = {e: 0 for e in elements}

    # Find with path compression
    def find(self, x):
        # Path compression
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    # Union by rank
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False  # Already connected; adding this edge would create a cycle

        # If the ranks are different, attach the smaller tree under the larger one
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        return True


# Read input lines from a file
def read_lines():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as f:
            lines = [line.strip() for line in f if line.strip()]
    else:
        lines = [line.strip() for line in sys.stdin if line.strip()]
    return lines


# Kruskal's algorithm to find the minimum spanning tree (MST)
def kruskal_mst(sites, trails):
    num_sites = len(sites)
    if num_sites <= 1:
        return [], 0

    uf = UnionFind(sites)

    # Python's sorted() uses Timsort, which is guaranteed stable:
    # trails with equal cost remain in their exact input order.
    sorted_trails = sorted(trails, key=lambda edge: edge[2])

    chosen = []
    total_cost = 0
    needed = num_sites - 1

    # Iterate through the sorted edges and add them to the MST if they connect two different components
    for u, v, cost, original_line in sorted_trails:
        if uf.union(u, v):
            chosen.append(original_line)
            total_cost += cost
            # Stop immediately once every site is connected
            if len(chosen) == needed:
                break

    # If we didn't choose enough edges to connect all sites, return None
    if len(chosen) < needed:
        return None, None

    return chosen, total_cost


# Main function to read input, compute the MST, and print the results
def main():
    lines = read_lines()
    if not lines:
        return

    sites = lines[0].split()
    trails = []
    for line in lines[1:]:
        parts = line.split()
        u, v, cost = parts[0], parts[1], int(parts[2])
        trails.append((u, v, cost, f"{u} {v} {cost}"))

    chosen, total_cost = kruskal_mst(sites, trails)
    if chosen is None:
        print("Cannot connect all sites")
    else:
        print("Trails to pave:")
        for trail_str in chosen:
            if len(trail_str) == 0:
                print("None")
            else:
                print(trail_str)
        print(f"Total cost: {total_cost}")

# Entry point for the script
if __name__ == "__main__":
    main()
# Final Exam - Problem 2
# Name: Anas Sallam
# Course: CS526 - Data Structures and Algorithms

import heapq
import sys

# Read input from a file
def read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as f:
            data = f.read().split()
    else:
        data = sys.stdin.read().split()
    return data

# Simulate the flood and determine if the village is safe or flooded
def simulate_flood(n, threshold, drain, cracks):
    heap = []
    active_sum = 0  # Sum of current sizes of all unfixed cracks in the heap
    water = 0
    max_water = 0
    t = 0
    idx = 0

    while idx < n or heap:
        # Time optimization: when no unfixed cracks remain and the next crack
        # arrives in the future, fast-forward across the idle gap in O(1).
        if not heap and idx < n and cracks[idx][0] > t:
            gap = cracks[idx][0] - t
            water = max(0, water - gap * drain)
            t = cracks[idx][0]

        # All new cracks appearing at time t arrive
        while idx < n and cracks[idx][0] == t:
            arrival_t, init_size = cracks[idx]
            heapq.heappush(heap, -(init_size - arrival_t))
            active_sum += init_size
            idx += 1

        # Instantly fix the largest available crack
        if heap:
            neg_base = heapq.heappop(heap)
            largest_size = -neg_base + t
            active_sum -= largest_size

        # Adjust floodwaters and check threshold
        water = max(0, water + active_sum - drain)
        if water >= threshold:
            return ("FLOOD", t, water)
        if water > max_water:
            max_water = water

        # Remaining unfixed cracks each grow by 1 at the end of time unit t
        active_sum += len(heap)
        t += 1

    return ("SAFE", max_water)

# Main function to read input, simulate the flood, and print the results
def main():
    tokens = read_input()
    if not tokens:
        return

    n = int(tokens[0])
    threshold = int(tokens[1])
    drain = int(tokens[2])

    cracks = []
    pos = 3
    for _ in range(n):
        arrival_t = int(tokens[pos])
        size = int(tokens[pos + 1])
        cracks.append((arrival_t, size))
        pos += 2

    # Simulate the flood and print the results
    result = simulate_flood(n, threshold, drain, cracks)
    for line in result:
        print(line)

# Entry point for the script
if __name__ == "__main__":
    main()
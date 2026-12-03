# Assignment 7 - Problem 1
# Name: Anas S.
# Course: CS526 - Data Structures and Algorithms
# Date: 2026-11-30

import sys

# Function to read non-negative integers from a file
def read_integers(filepath):
    values = []
    with open(filepath, "r") as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                values.append(int(stripped))
    return values

# Merge two sorted lists into one sorted list
def merge(left, right):
    merged = []
    i = 0 # Pointer for the left list
    j = 0 # Pointer for the right list
    # Traverse both lists and merge them in sorted order
    while i < len(left) and j < len(right):
        # Compare the current elements of both lists and append the smaller one to the merged list
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append any remaining elements from the left list
    while i < len(left):
        merged.append(left[i])
        i += 1

    # Append any remaining elements from the right list
    while j < len(right):
        merged.append(right[j])
        j += 1

    # Return the merged sorted list
    return merged

# Merge sort implementation
def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left_sorted = merge_sort(arr[:mid])
    right_sorted = merge_sort(arr[mid:])
    return merge(left_sorted, right_sorted)

# Main function to read input, sort, and print results
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 merge_sort.py <input_file>")
        sys.exit(1)

    values = read_integers(sys.argv[1])
    print("Input values:")
    print(values)

    sorted_values = merge_sort(values)
    print("\nSorted values:")
    print(sorted_values)

# Entry point for the script
if __name__ == "__main__":
    main()
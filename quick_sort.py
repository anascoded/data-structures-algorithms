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

# Function to find the index of the median of three values in the array
def median_of_three_index(arr, low, high):
    mid = (low + high) // 2
    a, b, c = arr[low], arr[mid], arr[high]
    # Determine the median value and return its index
    if (a <= b <= c) or (c <= b <= a):
        return mid
    elif (b <= a <= c) or (c <= a <= b):
        return low
    else:
        return high

# Function to partition the array around a pivot using Lomuto's scheme
def partition(arr, low, high):
    pivot_idx = median_of_three_index(arr, low, high)
    # Move pivot to the end for Lomuto-style partitioning
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    pivot = arr[high]

    i = low - 1 # Pointer for the smaller element
    # Traverse the array and rearrange elements based on the pivot
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Swap the pivot back to its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# Quick sort implementation
def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

# Main function to read input, sort, and print results
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 quick_sort.py <input_file>")
        sys.exit(1)

    values = read_integers(sys.argv[1])
    print("Input values:")
    print(values)

    sorted_values = values[:]
    if len(sorted_values) > 1:
        quick_sort(sorted_values, 0, len(sorted_values) - 1)

    print("\nSorted values:")
    print(sorted_values)

# Entry point for the script
if __name__ == "__main__":
    main()
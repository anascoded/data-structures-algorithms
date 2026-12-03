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

# Insertion sort implementation
def insertion_sort(arr):
    result = arr[:]
    
    # Perform insertion sort
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        # Move elements of result[0..i-1], that are greater than key, to one position ahead of their current position
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result

# Main function to read input, sort, and print results
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 insertion_sort.py <input_file>")
        sys.exit(1)

    values = read_integers(sys.argv[1])
    print("Input values:")
    print(values)

    sorted_values = insertion_sort(values)
    print("\nSorted values:")
    print(sorted_values)

# Entry point for the script
if __name__ == "__main__":
    main()
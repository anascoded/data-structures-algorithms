# Assignment 7 - Problem 2
# Name: Anas S.
# Course: CS526 - Data Structures and Algorithms
# Date: 2026-11-30

import sys

# Function to read non-negative integers from a file
def read_non_negative_integers(filepath):
    values = []
    with open(filepath, "r") as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                val = int(stripped)
                if val < 0:
                    raise ValueError(f"Negative integer encountered: {val}")
                values.append(val)
    return values

# Counting sort implementation for a specific digit
def counting_sort_by_digit(arr, exp, base=10):
    n = len(arr)
    output = [0] * n
    count = [0] * base

    # 1. Count occurrences of each digit at position `exp`
    for num in arr:
        digit = (num // exp) % base
        count[digit] += 1

    # 2. Convert counts into cumulative ending positions
    for d in range(1, base):
        count[d] += count[d - 1]

    # 3. Traverse right-to-left to preserve stability of prior passes
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % base
        count[digit] -= 1
        output[count[digit]] = arr[i]

    # 4. Return the output array
    return output

# Radix sort implementation
def radix_sort(arr, base=10):
    if len(arr) <= 1:
        return arr[:]

    # Find maximum value manually without built-in max()
    max_val = arr[0]
    for num in arr[1:]:
        if num > max_val:
            max_val = num

    # Perform counting sort for each digit, starting from least significant digit
    result = arr[:] # Make a copy of the original array to avoid modifying it
    exp = 1 # Start with the least significant digit (1s place)
    # Continue sorting while there are more digits to process
    while max_val // exp > 0:
        result = counting_sort_by_digit(result, exp, base)
        exp *= base

    # Return the sorted result
    return result

# Main function to read input, sort, and print results
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 radix_sort.py <input_file>")
        sys.exit(1)

    values = read_non_negative_integers(sys.argv[1])
    print("Input values:")
    print(values)

    sorted_values = radix_sort(values, base=10)
    print("\nSorted values:")
    print(sorted_values)

# Entry point for the script
if __name__ == "__main__":
    main()
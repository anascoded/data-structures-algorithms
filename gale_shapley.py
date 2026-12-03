# Assignment 7 - Problem 3
# Name: Anas S.
# Course: CS526 - Data Structures and Algorithms
# Date: 2026-11-30

from collections import deque
import sys


# Function to parse and validate the input file
def parse_and_validate(filepath):
    try:
        with open(filepath, "r") as f:
            raw_lines = [line.strip() for line in f if line.strip()]
    except OSError as e:
        return None, f"Error: Could not open file '{filepath}': {e}"

    if not raw_lines:
        return None, "Invalid input: file is empty."

    # 1. First non-blank line must be a positive integer n
    first_tokens = raw_lines[0].split()
    if len(first_tokens) != 1:
        return (
            None,
            f"Invalid input: first non-blank line '{raw_lines[0]}' is not a single integer.",
        )

    # Validate that n is a positive integer
    try:
        n = int(first_tokens[0])
    except ValueError:
        return (
            None,
            f"Invalid input: '{first_tokens[0]}' is not a valid integer.",
        )

    # Validate that n is positive
    if n <= 0:
        return None, f"Invalid input: n must be a positive integer, got {n}."

    # 2. Must have exactly 2n person lines after the first line
    person_lines = raw_lines[1:]
    if len(person_lines) != 2 * n:
        return (
            None,
            f"Invalid input: expected {2 * n} person lines for n={n}, found {len(person_lines)}.",
        )

    # Split the person lines into men and women
    men_lines = person_lines[:n]
    women_lines = person_lines[n:]

    # Validate that each man's name is unique within the men's list
    seen_men = set()
    men_order = []
    men_raw_prefs = {}

    # Validate each man's preference list contains each of the n women exactly once
    for line in men_lines:
        tokens = line.split()
        name = tokens[0]
        if name in seen_men:
            return (
                None,
                f"Invalid input: duplicate man name '{name}'.",
            )
        seen_men.add(name)
        men_order.append(name)
        men_raw_prefs[name] = tokens[1:]

    # Validate that each woman's name is unique within the women's list
    seen_women = set()
    women_order = []
    women_raw_prefs = {}

    # Validate each woman's preference list contains each of the n men exactly once
    for line in women_lines:
        tokens = line.split()
        name = tokens[0]
        if name in seen_women:
            return (
                None,
                f"Invalid input: duplicate woman name '{name}'.",
            )
        seen_women.add(name)
        women_order.append(name)
        women_raw_prefs[name] = tokens[1:]

    # Validate that each man's preference list contains each of the n women exactly once
    men_set = set(men_order)
    women_set = set(women_order)

    # 3. Validate each man's preference list contains each of the n women exactly once
    for man in men_order:
        prefs = men_raw_prefs[man]
        if len(prefs) != n or set(prefs) != women_set:
            return (
                None,
                f"Invalid input: man '{man}' does not list all {n} women exactly once.",
            )

    # 4. Validate each woman's preference list contains each of the n men exactly once
    women_rank = {}
    for woman in women_order:
        prefs = women_raw_prefs[woman]
        if len(prefs) != n or set(prefs) != men_set:
            return (
                None,
                f"Invalid input: woman '{woman}' does not list all {n} men exactly once.",
            )
        # Store O(1) lookup table: lower index = higher preference
        women_rank[woman] = {man: rank for rank, man in enumerate(prefs)}

    # If all validations pass, return the parsed data
    return (raw_lines, n, men_order, men_raw_prefs, women_order, women_rank), None


# Gale-Shapley algorithm implementation
def gale_shapley(men_order, men_prefs, women_rank):
    unmatched_men = deque(men_order)
    next_proposal_idx = {man: 0 for man in men_order}
    woman_partner = {}  # Maps woman -> currently matched man

    # While there are unmatched men, let each propose to the next woman on their preference list
    while unmatched_men:
        man = unmatched_men.popleft()
        woman = men_prefs[man][next_proposal_idx[man]]
        next_proposal_idx[man] += 1

        # If the woman is unmatched, she accepts the proposal
        if woman not in woman_partner:
            woman_partner[woman] = man
        else:
            current_partner = woman_partner[woman]
            # Smaller rank index means higher preference
            if women_rank[woman][man] < women_rank[woman][current_partner]:
                woman_partner[woman] = man
                unmatched_men.append(current_partner)
            else:
                unmatched_men.append(man)

    # Return the final matching as a dictionary mapping each woman to her matched man
    return woman_partner


# Function to read the input file, parse it, and run the Gale-Shapley algorithm
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 gale_shapley.py <input_file>")
        sys.exit(1)

    # Parse and validate the input file
    parsed, error = parse_and_validate(sys.argv[1])
    if error is not None:
        print(error)
        sys.exit(1)

    # Unpack the parsed data
    raw_lines, _, men_order, men_prefs, women_order, women_rank = parsed

    # Print the input first as required
    for line in raw_lines:
        print(line)
    print()

    # Run the Gale-Shapley algorithm
    woman_partner = gale_shapley(men_order, men_prefs, women_rank)

    # Print couples in the same order the women appear in the input file
    for woman in women_order:
        print(f"{woman_partner[woman]} {woman}")


# Entry point for the script
if __name__ == "__main__":
    main()
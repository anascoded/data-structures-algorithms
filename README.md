# Coding Assignment 7

## Introduction

This repository contains implementations for CS526 Homework Assignment 7. The problems in the assignment revolve around comparison-based sorting, non-comparison sorting, and stable matching. Problem 1 is the implementation of Merge Sort, Quick Sort, and Insertion Sort. Problem 2 involves implementing LSD radix sort using a stable Counting Sort to sort the list on each pass per digit. Problem 3 asks for the implementation of Gale-Shapley Algorithm to compute stable matching on $n$ men and $n$ women, with validation of the provided file.

---

## Algorithm

### Problem 1: Merge Sort, Quick Sort, and Insertion Sort

All three programs share the same structure. `read_integers` reads one integer per line (skipping blank lines), the program prints the input values, sorts a copy, and prints the sorted values.

**Merge Sort (`merge_sort.py`)**

- **Central idea:** Sorting is easy when each half is already sorted, because two sorted lists can be merged in one linear pass. Merge sort keeps splitting the list in half until the pieces have one element (trivially sorted), then merges the pieces back together. To merge, it compares the front elements of the two sorted lists, moves the smaller one to the output, and repeats until one list is empty. The leftovers of the other list are appended as they are, since they are already sorted and all at least as large as what was output.
- **Divide:** `merge_sort` returns a copy if the list has at most one element. Otherwise, it splits the list at `mid = len(arr) // 2` and recursively sorts each half.
- **Combine:** `merge` walks two sorted lists with pointers `i` and `j`, always appending the smaller front element, then appends whatever remains of either list. The comparison `left[i] <= right[j]` takes from the left list on ties, which keeps the sort stable.
- **Complexity:** $O(n \log n)$ time in the best, average, and worst cases, and $O(n)$ auxiliary space for the merged lists.

**Quick Sort (`quick_sort.py`)**

- **Central idea:** Pick a pivot and rearrange the range so that everything less than or equal to the pivot is on its left and everything greater is on its right. The pivot is then in its final sorted position, and the two sides are sorted independently by recursion. All of the work happens during partitioning, and nothing needs to be merged afterward.
- **Pivot selection:** `median_of_three_index` compares the first, middle, and last elements and returns the index of the median value. This avoids the worst case on already sorted or reverse-sorted input.
- **Partition:** `partition` swaps the chosen pivot to the end of the range and applies Lomuto's scheme. A pointer `i` marks the end of the "less than or equal to pivot" region, and every `arr[j] <= pivot` is swapped into it. Finally the pivot is swapped into position `i + 1`, which is its final sorted index.
- **Recursion:** `quick_sort` partitions the range `[low, high]` and recurses on `[low, p - 1]` and `[p + 1, high]`. It sorts in place on a copy of the input.
- **Complexity:** $O(n \log n)$ average time and $O(n^2)$ worst case, with $O(\log n)$ average recursion depth. The sort is not stable.

**Insertion Sort (`insertion_sort.py`)**

- **Central idea:** The list is split into a sorted part on the left and an unsorted part on the right, and the sorted part starts as just the first element. Each step takes the next unsorted value (the `key`), shifts every larger value in the sorted part one slot to the right, and drops the `key` into the gap. After processing index `i`, the first `i + 1` elements are sorted.
- **Procedure:** Starting at index 1, each element (`key`) is compared with the sorted prefix to its left. Larger elements are shifted one position right until the correct slot is found, and `key` is placed there.
- **Complexity:** $O(n^2)$ time in the average and worst cases, $O(n)$ on already sorted input, and $O(1)$ extra space beyond the copy. The strict comparison `result[j] > key` keeps the sort stable.

### Problem 2: Radix Sort

The program (`radix_sort.py`) sorts non-negative integers with least-significant-digit (LSD) radix sort in base 10. `read_non_negative_integers` raises a `ValueError` if any negative value is found.

- **Finding the number of passes:** The maximum value is found with a manual scan (no built-in `max()`). The main loop runs while `max_val // exp > 0`, with `exp` starting at 1 and multiplying by the base each pass, so the number of passes equals the number of digits in the largest value.
- **Per-digit counting sort (`counting_sort_by_digit`):**
  1. Count how many numbers have each digit `(num // exp) % base`.
  2. Convert the counts into cumulative counts, so `count[d]` becomes the end position of digit `d` in the output.
  3. Traverse the input from right to left, decrement the count for each digit, and place the number at that index. Going right to left preserves the order of equal digits, which is what makes each pass stable and the whole radix sort correct.
  4. Return the output list, which becomes the input to the next pass.
- **How radix sort works:** Instead of comparing numbers to each other, radix sort sorts them one digit at a time, from the least significant digit (the ones place) to the most significant. Each pass reorders the whole list by a single digit using counting sort. After the final pass on the most significant digit, the list is fully sorted.
- **Why each digit pass must be stable:** A stable pass keeps numbers with equal digits in the same relative order as before the pass. This matters because each pass only looks at one digit, and the earlier passes are what break ties in the later ones. For example, sorting `[25, 21, 13]` by the ones digit gives `[21, 13, 25]`. In the tens pass, `21` and `25` tie on the tens digit 2, and a stable pass keeps them in the order the ones pass gave them, producing `[13, 21, 25]`. An unstable pass is free to put `25` before `21`, giving `[13, 25, 21]`, which is wrong because the ones-digit work was thrown away. The counting sort in this code is stable because it fills the output right to left.
- **Complexity:** With $n$ numbers, base $b$, and $d$ digits in the largest value, the running time is $O(d(n + b))$ and the space is $O(n + b)$. With a fixed base of 10 this is $O(dn)$.

### Problem 3: Stable Matching (Gale-Shapley Algorithm)

The program (`gale_shapley.py`) reads a file describing $n$ men and $n$ women with their preference lists and prints a stable matching. A matching is stable if there is no man and woman who are not matched to each other but both prefer each other to their current partners.

**Input format:** The first non-blank line is $n$. The next $n$ lines are the men, and the following $n$ lines are the women. Each line is a name followed by that person's complete preference list.

**Parsing and validation (`parse_and_validate`):**

1. The file must open and must not be empty.
2. The first line must be a single positive integer $n$.
3. There must be exactly $2n$ person lines after it. The first $n$ are men and the last $n$ are women.
4. Names must be unique within the men and within the women.
5. Each man's list must contain each of the $n$ women exactly once, and each woman's list must contain each of the $n$ men exactly once. This is checked with a length check plus a set comparison.
6. For each woman, a dictionary `women_rank[woman][man]` is built where a lower number means a higher preference. This allows an $O(1)$ comparison between two suitors later.

Any failure returns a descriptive error message, which `main` prints before exiting with status 1.

**Data structures:**

| Name                | Structure                                | Purpose                                                                                                                                                      |
| ------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `men_prefs`         | `dict`: man -> list of women, best first | Each man's preference list. `men_prefs[man][k]` is his $k$-th choice, so the next proposal is found by index.                                                |
| `women_rank`        | `dict` of `dict`s: woman -> {man: rank}  | Each woman's ranking, built from her list so a lower rank means a higher preference. Comparing two suitors is an $O(1)$ lookup instead of scanning her list. |
| `woman_partner`     | `dict`: woman -> man                     | The current matches. A woman who is not a key is still free. At the end this is the final matching.                                                          |
| `unmatched_men`     | `collections.deque` of names             | The list of free men. `popleft` takes the next man to propose, and `append` puts a rejected or dumped man back in $O(1)$.                                    |
| `next_proposal_idx` | `dict`: man -> int                       | The position of the next woman each man will propose to, so no man ever proposes to the same woman twice.                                                    |

`men_order` and `women_order` are lists that keep the order of appearance in the input, so the output can follow the input order.

**Matching (`gale_shapley`):** The men propose.

- `unmatched_men` is a `deque` of free men, `next_proposal_idx` tracks the next woman each man will propose to, and `woman_partner` maps each woman to her current man.
- While the queue is not empty, a man is popped and proposes to the best woman he has not yet proposed to.
- If she is free, she accepts. If she is engaged, she compares the proposer with her current partner using `women_rank`. She keeps the one she prefers, and the other man goes back to the end of the queue.
- When the queue is empty, everyone is matched and `woman_partner` is the final matching.

**Why the final matching is stable:**

- **Everyone ends up matched.** A man only becomes free again when he is rejected or replaced, and then he moves on to the next woman on his list. A woman who has received a proposal stays matched from then on, because she only ever swaps her partner for a better one. If some man ran out of women, he would have proposed to all $n$ of them, so all $n$ women would be matched, which leaves no room for him. That is impossible, so the loop ends with a perfect matching.
- **No blocking pair exists.** Suppose man $m$ and woman $w$ are not matched to each other, and $m$ prefers $w$ to his final partner. Men propose in order of preference, so $m$ must have proposed to $w$ before reaching his final partner. At that moment $w$ either rejected him or accepted him and later dropped him, and either way she was then holding a partner she preferred to $m$. Since a woman's partner can only get better over time, her final partner is at least as good as that one, so $w$ prefers her final partner to $m$. The pair $(m, w)$ is therefore not blocking. This holds for every such pair, so the matching is stable.

**Output (`main`):** The program echoes the non-blank input lines, prints a blank line, and then prints each couple as `man woman`, in the order the women appear in the input.

**Complexity:** Each man proposes to each woman at most once, so there are at most $n^2$ proposals, each handled in $O(1)$. Validation and rank-table construction are also $O(n^2)$. The total time and space are $O(n^2)$. The result is the man-optimal stable matching, which is the best stable outcome for every man and the worst for every woman.

---

## Interesting Aspects

- **Stability from Right-to-Left Traversal:** Radix sort only works because every digit pass is stable. Filling the output array from the right with cumulative counts guarantees that numbers with the same digit keep the order produced by the previous, less significant pass.
- **Median-of-Three Pivoting:** Choosing the median of the first, middle, and last elements makes quick sort behave well on sorted and reverse-sorted data, which would otherwise trigger its $O(n^2)$ worst case with a fixed first or last pivot.
- **Same Output, Different Costs:** The three Problem 1 sorts produce identical results but with different tradeoffs. Merge sort has guaranteed $O(n \log n)$ time at the cost of $O(n)$ extra space, quick sort is fast in practice but not stable, and insertion sort is simple, stable, and very quick on nearly sorted data.
- **Constant-Time Preference Lookups:** Precomputing `women_rank` turns the question "does she prefer man A or man B?" from an $O(n)$ list scan into an $O(1)$ dictionary lookup, which is what keeps the whole algorithm at $O(n^2)$.
- **Termination Without Index Errors:** Because every preference list is complete, a free man always has a woman left to propose to. The validation step is what guarantees this property before the algorithm runs.

---

## How to Run

### Problem 1: Merge Sort, Quick Sort, and Insertion Sort

Each script takes one input file containing one non-negative integer per line:

```bash
python3 merge_sort.py problem1_res/small.txt
```

```bash
python3 merge_sort.py problem1_res/medium.txt
```

```bash
python3 merge_sort.py problem1_res/large.txt
```

```bash
python3 quick_sort.py problem1_res/small.txt
```

```bash
python3 quick_sort.py problem1_res/medium.txt
```

```bash
python3 quick_sort.py problem1_res/large.txt
```

```bash
python3 insertion_sort.py problem1_res/small.txt
```

```bash
python3 insertion_sort.py problem1_res/medium.txt
```

```bash
python3 insertion_sort.py problem1_res/large.txt
```

### Problem 2: Radix Sort

Run the script against the test input files:

```bash
python3 radix_sort.py problem2_res/small.txt
```

```bash
python3 radix_sort.py problem2_res/medium.txt
```

```bash
python3 radix_sort.py problem2_res/large.txt
```

### Problem 3: Stable Matching (Gale-Shapley Algorithm)

Run the script against the test input files:

For example:

```bash
python3 gale_shapley.py problem3_res/marriage_ten.txt
```

```bash
python3 gale_shapley.py problem3_res/marriage_hundred.txt
```

```bash
python3 gale_shapley.py problem3_res/marriage_thousand.txt
```
See `problem3_res/marriage_thousand_output.txt` for this command's output.

```bash
python3 gale_shapley.py problem3_res/badInput.txt
```

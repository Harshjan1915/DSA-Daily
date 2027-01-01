# 3993. Maximum Value of an Alternating Sequence

- **Date:** 2027-01-01
- **Difficulty:** Medium
- **Topics:** Math, Greedy
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)maximum-value-of-an-alternating-sequence/

## Problem Statement

You are given three integers `n`, `s`, and `m`.

A sequence `seq` of integers of length `n` is considered **valid** if:

- `seq[0] = s`.

- The sequence is **alternating**, meaning that either:

- `seq[0] > seq[1] < seq[2] > ...`, or

- `seq[0] < seq[1] > seq[2] < ...`.

- For every adjacent pair, `|seq[i] - seq[i - 1]| <= m`.

A sequence of length 1 is considered alternating.

Return the **maximum** possible element that can appear in any valid sequence.

**Example 1:**

**Input:** n = 4, s = 3, m = 5

**Output:** 12

**Explanation:**

- One valid sequence is `[3, 8, 7, 12]`.

- The maximum element in the sequence is 12.

**Example 2:**

**Input:** n = 2, s = 4, m = 3

**Output:** 7

**Explanation:**

- One valid sequence is `[4, 7]`.

- The maximum element in the sequence is 7.

**Constraints:**

- `1 <= n, s <= 109`

- `1 <= m <= 105`

## My Solution

```python
class Solution:
    def maximumValue(self, n: int, s: int, m: int) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def maximumValue(self, n: int, s: int, m: int) -> int:
        if n == 1:
            return s
        return s + n // 2 * (m - 1) + 1
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/3900-3999/3993.Maximum%20Value%20of%20an%20Alternating%20Sequence/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/3900-3999/3993.Maximum%20Value%20of%20an%20Alternating%20Sequence/Solution.py)*

</details>

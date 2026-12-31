# 1963. Minimum Number of Swaps to Make the String Balanced

- **Date:** 2026-12-31
- **Difficulty:** Medium
- **Topics:** Two Pointers, String, Stack, Greedy, Bracket Sequences
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)minimum-number-of-swaps-to-make-the-string-balanced/

## Problem Statement

You are given a **0-indexed** string `s` of **even** length `n`. The string consists of **exactly** `n / 2` opening brackets `'['` and `n / 2` closing brackets `']'`.

A string is called **balanced** if and only if:

- It is the empty string, or

- It can be written as `AB`, where both `A` and `B` are **balanced** strings, or

- It can be written as `[C]`, where `C` is a **balanced** string.

You may swap the brackets at **any** two indices **any** number of times.

Return the **minimum** number of swaps to make `s` **balanced**.

**Example 1:**

```
Input: s = "][]["
Output: 1
Explanation: You can make the string balanced by swapping index 0 with index 3.
The resulting string is "[[]]".
```

**Example 2:**

```
Input: s = "]]][[["
Output: 2
Explanation: You can do the following to make the string balanced:
- Swap index 0 with index 4. s = "[]][][".
- Swap index 1 with index 5. s = "[[][]]".
The resulting string is "[[][]]".
```

**Example 3:**

```
Input: s = "[]"
Output: 0
Explanation: The string is already balanced.
```

**Constraints:**

- `n == s.length`

- `2 <= n <= 106`

- `n` is even.

- `s[i]` is either `'[' `or `']'`.

- The number of opening brackets `'['` equals `n / 2`, and the number of closing brackets `']'` equals `n / 2`.

## My Solution

```python
class Solution:
    def minSwaps(self, s: str) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def minSwaps(self, s: str) -> int:
        x = 0
        for c in s:
            if c == "[":
                x += 1
            elif x:
                x -= 1
        return (x + 1) >> 1
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/1900-1999/1963.Minimum%20Number%20of%20Swaps%20to%20Make%20the%20String%20Balanced/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/1900-1999/1963.Minimum%20Number%20of%20Swaps%20to%20Make%20the%20String%20Balanced/Solution.py)*

</details>

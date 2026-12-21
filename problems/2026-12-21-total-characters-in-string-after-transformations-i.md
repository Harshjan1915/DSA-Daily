# 3335. Total Characters in String After Transformations I

- **Date:** 2026-12-21
- **Difficulty:** Medium
- **Topics:** Hash Table, Math, String, Dynamic Programming, Counting
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)total-characters-in-string-after-transformations-i/

## Problem Statement

You are given a string `s` and an integer `t`, representing the number of **transformations** to perform. In one **transformation**, every character in `s` is replaced according to the following rules:

- If the character is `'z'`, replace it with the string `"ab"`.

- Otherwise, replace it with the **next** character in the alphabet. For example, `'a'` is replaced with `'b'`, `'b'` is replaced with `'c'`, and so on.

Return the **length** of the resulting string after **exactly** `t` transformations.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** s = "abcyy", t = 2

**Output:** 7

**Explanation:**

- **First Transformation (t = 1)**:

- `'a'` becomes `'b'`

- `'b'` becomes `'c'`

- `'c'` becomes `'d'`

- `'y'` becomes `'z'`

- `'y'` becomes `'z'`

- String after the first transformation: `"bcdzz"`

- **Second Transformation (t = 2)**:

- `'b'` becomes `'c'`

- `'c'` becomes `'d'`

- `'d'` becomes `'e'`

- `'z'` becomes `"ab"`

- `'z'` becomes `"ab"`

- String after the second transformation: `"cdeabab"`

- **Final Length of the string**: The string is `"cdeabab"`, which has 7 characters.

**Example 2:**

**Input:** s = "azbk", t = 1

**Output:** 5

**Explanation:**

- **First Transformation (t = 1)**:

- `'a'` becomes `'b'`

- `'z'` becomes `"ab"`

- `'b'` becomes `'c'`

- `'k'` becomes `'l'`

- String after the first transformation: `"babcl"`

- **Final Length of the string**: The string is `"babcl"`, which has 5 characters.

**Constraints:**

- `1 <= s.length <= 105`

- `s` consists only of lowercase English letters.

- `1 <= t <= 105`

## My Solution

```python
class Solution:
    def lengthAfterTransformations(self, s: str, t: int) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def lengthAfterTransformations(self, s: str, t: int) -> int:
        f = [[0] * 26 for _ in range(t + 1)]
        for c in s:
            f[0][ord(c) - ord("a")] += 1
        for i in range(1, t + 1):
            f[i][0] = f[i - 1][25]
            f[i][1] = f[i - 1][0] + f[i - 1][25]
            for j in range(2, 26):
                f[i][j] = f[i - 1][j - 1]
        mod = 10**9 + 7
        return sum(f[t]) % mod
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/3300-3399/3335.Total%20Characters%20in%20String%20After%20Transformations%20I/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/3300-3399/3335.Total%20Characters%20in%20String%20After%20Transformations%20I/Solution.py)*

</details>

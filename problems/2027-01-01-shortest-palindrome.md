# 214. Shortest Palindrome

- **Date:** 2027-01-01
- **Difficulty:** Hard
- **Topics:** String, Rolling Hash, String Matching, Hash Function, Manacher, Z Algorithm, Knuth–Morris–Pratt Algorithm
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)shortest-palindrome/

## Problem Statement

You are given a string `s`. You can convert `s` to a palindrome by adding characters in front of it.

Return the shortest palindrome you can find by performing this transformation.

**Example 1:**

```
Input: s = "aacecaaa"
Output: "aaacecaaa"
```

**Example 2:**

```
Input: s = "abcd"
Output: "dcbabcd"
```

**Constraints:**

- `0 <= s.length <= 5 * 104`

- `s` consists of lowercase English letters only.

## My Solution

```python
class Solution:
    def shortestPalindrome(self, s: str) -> str:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def shortestPalindrome(self, s: str) -> str:
        base = 131
        mod = 10**9 + 7
        n = len(s)
        prefix = suffix = 0
        mul = 1
        idx = 0
        for i, c in enumerate(s):
            prefix = (prefix * base + (ord(c) - ord('a') + 1)) % mod
            suffix = (suffix + (ord(c) - ord('a') + 1) * mul) % mod
            mul = (mul * base) % mod
            if prefix == suffix:
                idx = i + 1
        return s if idx == n else s[idx:][::-1] + s
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/0200-0299/0214.Shortest%20Palindrome/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/0200-0299/0214.Shortest%20Palindrome/Solution.py)*

</details>

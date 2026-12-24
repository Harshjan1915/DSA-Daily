# 1624. Largest Substring Between Two Equal Characters

- **Date:** 2026-12-24
- **Difficulty:** Easy
- **Topics:** Hash Table, String
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)largest-substring-between-two-equal-characters/

## Problem Statement

Given a string `s`, return the length of the longest substring between two equal characters, excluding the two characters. If there is no such substring return `-1`.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: s = "aa"
Output: 0
Explanation: The optimal substring here is an empty substring between the two 'a's.
```

**Example 2:**

```
Input: s = "abca"
Output: 2
Explanation: The optimal substring here is "bc".
```

**Example 3:**

```
Input: s = "cbzxy"
Output: -1
Explanation: There are no characters that appear twice in s.
```

**Constraints:**

- `1 <= s.length <= 300`

- `s` contains only lowercase English letters.

## My Solution

```python
class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        d = [-1] * 26
        ans = -1
        for i, c in enumerate(s):
            j = ord(c) - ord("a")
            if d[j] == -1:
                d[j] = i
            else:
                ans = max(ans, i - d[j] - 1)
        return ans
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/1600-1699/1624.Largest%20Substring%20Between%20Two%20Equal%20Characters/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/1600-1699/1624.Largest%20Substring%20Between%20Two%20Equal%20Characters/Solution.py)*

</details>

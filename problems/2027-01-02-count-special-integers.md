# 2376. Count Special Integers

- **Date:** 2027-01-02
- **Difficulty:** Hard
- **Topics:** Math, Dynamic Programming
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)count-special-integers/

## Problem Statement

We call a positive integer **special** if all of its digits are **distinct**.

Given a **positive** integer `n`, return the number of special integers that belong to the interval `[1, n]`.

**Example 1:**

```
Input: n = 20
Output: 19
Explanation: All the integers from 1 to 20, except 11, are special. Thus, there are 19 special integers.
```

**Example 2:**

```
Input: n = 5
Output: 5
Explanation: All the integers from 1 to 5 are special.
```

**Example 3:**

```
Input: n = 135
Output: 110
Explanation: There are 110 integers from 1 to 135 that are special.
Some of the integers that are not special are: 22, 114, and 131.
```

**Constraints:**

- `1 <= n <= 2 * 109`

## My Solution

```python
class Solution:
    def countSpecialNumbers(self, n: int) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def countSpecialNumbers(self, n: int) -> int:
        @cache
        def dfs(i: int, mask: int, lead: bool, limit: bool) -> int:
            if i >= len(s):
                return int(lead ^ 1)
            up = int(s[i]) if limit else 9
            ans = 0
            for j in range(up + 1):
                if mask >> j & 1:
                    continue
                if lead and j == 0:
                    ans += dfs(i + 1, mask, True, limit and j == up)
                else:
                    ans += dfs(i + 1, mask | 1 << j, False, limit and j == up)
            return ans

        s = str(n)
        return dfs(0, 0, True, True)
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/2300-2399/2376.Count%20Special%20Integers/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/2300-2399/2376.Count%20Special%20Integers/Solution.py)*

</details>

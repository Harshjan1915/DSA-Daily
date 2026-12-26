# 2769. Find the Maximum Achievable Number

- **Date:** 2026-12-26
- **Difficulty:** Easy
- **Topics:** Math
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)find-the-maximum-achievable-number/

## Problem Statement

Given two integers, `num` and `t`. A **number**`x` is**achievable** if it can become equal to `num` after applying the following operation **at most** `t` times:

- Increase or decrease `x` by `1`, and simultaneously increase or decrease `num` by `1`.

Return the **maximum**possible value of `x`.

**Example 1:**

**Input:** num = 4, t = 1

**Output:** 6

**Explanation:**

Apply the following operation once to make the maximum achievable number equal to `num`:

- Decrease the maximum achievable number by 1, and increase `num` by 1.

**Example 2:**

**Input:** num = 3, t = 2

**Output:** 7

**Explanation:**

Apply the following operation twice to make the maximum achievable number equal to `num`:

- Decrease the maximum achievable number by 1, and increase `num` by 1.

**Constraints:**

- `1 <= num, t <= 50`

## My Solution

```python
class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        return num + t * 2
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/2700-2799/2769.Find%20the%20Maximum%20Achievable%20Number/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/2700-2799/2769.Find%20the%20Maximum%20Achievable%20Number/Solution.py)*

</details>

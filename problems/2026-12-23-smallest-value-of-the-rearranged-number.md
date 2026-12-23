# 2165. Smallest Value of the Rearranged Number

- **Date:** 2026-12-23
- **Difficulty:** Medium
- **Topics:** Math, Sorting
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)smallest-value-of-the-rearranged-number/

## Problem Statement

You are given an integer `num.` **Rearrange** the digits of `num` such that its value is **minimized** and it does not contain **any** leading zeros.

Return the rearranged number with minimal value.

Note that the sign of the number does not change after rearranging the digits.

**Example 1:**

```
Input: num = 310
Output: 103
Explanation: The possible arrangements for the digits of 310 are 013, 031, 103, 130, 301, 310.
The arrangement with the smallest value that does not contain any leading zeros is 103.
```

**Example 2:**

```
Input: num = -7605
Output: -7650
Explanation: Some possible arrangements for the digits of -7605 are -7650, -6705, -5076, -0567.
The arrangement with the smallest value that does not contain any leading zeros is -7650.
```

**Constraints:**

- `-1015 <= num <= 1015`

## My Solution

```python
class Solution:
    def smallestNumber(self, num: int) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def smallestNumber(self, num: int) -> int:
        neg = num < 0
        num = abs(num)
        cnt = [0] * 10
        while num:
            cnt[num % 10] += 1
            num //= 10
        ans = 0
        if neg:
            for i in reversed(range(10)):
                for _ in range(cnt[i]):
                    ans *= 10
                    ans += i
            return -ans
        if cnt[0]:
            for i in range(1, 10):
                if cnt[i]:
                    ans = i
                    cnt[i] -= 1
                    break
        for i in range(10):
            for _ in range(cnt[i]):
                ans *= 10
                ans += i
        return ans
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/2100-2199/2165.Smallest%20Value%20of%20the%20Rearranged%20Number/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/2100-2199/2165.Smallest%20Value%20of%20the%20Rearranged%20Number/Solution.py)*

</details>

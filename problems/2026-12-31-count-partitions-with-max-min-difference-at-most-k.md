# 3578. Count Partitions With Max-Min Difference at Most K

- **Date:** 2026-12-31
- **Difficulty:** Medium
- **Topics:** Array, Dynamic Programming, Queue, Sliding Window, Prefix Sum, Monotonic Queue
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)count-partitions-with-max-min-difference-at-most-k/

## Problem Statement

You are given an integer array `nums` and an integer `k`. Your task is to partition `nums` into one or more **non-empty** contiguous segments such that in each segment, the difference between its **maximum** and **minimum** elements is **at most** `k`.

Return the total number of ways to partition `nums` under this condition.

Since the answer may be too large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = [9,4,1,3,7], k = 4

**Output:** 6

**Explanation:**

There are 6 valid partitions where the difference between the maximum and minimum elements in each segment is at most `k = 4`:

- `[[9], [4], [1], [3], [7]]`

- `[[9], [4], [1], [3, 7]]`

- `[[9], [4], [1, 3], [7]]`

- `[[9], [4, 1], [3], [7]]`

- `[[9], [4, 1], [3, 7]]`

- `[[9], [4, 1, 3], [7]]`

**Example 2:**

**Input:** nums = [3,3,4], k = 0

**Output:** 2

**Explanation:**

There are 2 valid partitions that satisfy the given conditions:

- `[[3], [3], [4]]`

- `[[3, 3], [4]]`

**Constraints:**

- `2 <= nums.length <= 5 * 104`

- `1 <= nums[i] <= 109`

- `0 <= k <= 109`

## My Solution

```python
class Solution:
    def countPartitions(self, nums: List[int], k: int) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def countPartitions(self, nums: list[int], k: int) -> int:
        mod = 10**9 + 7
        sl = SortedList()
        n = len(nums)
        f = [1] + [0] * n
        g = [1] + [0] * n
        l = 1
        for r, x in enumerate(nums, 1):
            sl.add(x)
            while sl[-1] - sl[0] > k:
                sl.remove(nums[l - 1])
                l += 1
            f[r] = (g[r - 1] - (g[l - 2] if l >= 2 else 0) + mod) % mod
            g[r] = (g[r - 1] + f[r]) % mod
        return f[n]
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/3500-3599/3578.Count%20Partitions%20With%20Max-Min%20Difference%20at%20Most%20K/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/3500-3599/3578.Count%20Partitions%20With%20Max-Min%20Difference%20at%20Most%20K/Solution.py)*

</details>

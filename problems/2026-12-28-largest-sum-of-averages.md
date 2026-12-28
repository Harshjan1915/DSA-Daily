# 813. Largest Sum of Averages

- **Date:** 2026-12-28
- **Difficulty:** Medium
- **Topics:** Array, Dynamic Programming, Prefix Sum
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)largest-sum-of-averages/

## Problem Statement

You are given an integer array `nums` and an integer `k`. You can partition the array into **at most** `k` non-empty adjacent subarrays. The **score** of a partition is the sum of the averages of each subarray.

Note that the partition must use every integer in `nums`, and that the score is not necessarily an integer.

Return the maximum **score** you can achieve of all the possible partitions. Answers within `10-6` of the actual answer will be accepted.

**Example 1:**

```
Input: nums = [9,1,2,3,9], k = 3
Output: 20.00000
Explanation:
The best choice is to partition nums into [9], [1, 2, 3], [9]. The answer is 9 + (1 + 2 + 3) / 3 + 9 = 20.
We could have also partitioned nums into [9, 1], [2], [3, 9], for example.
That partition would lead to a score of 5 + 2 + 6 = 13, which is worse.
```

**Example 2:**

```
Input: nums = [1,2,3,4,5,6,7], k = 4
Output: 20.50000
```

**Constraints:**

- `1 <= nums.length <= 100`

- `1 <= nums[i] <= 104`

- `1 <= k <= nums.length`

## My Solution

```python
class Solution:
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:
        @cache
        def dfs(i: int, k: int) -> float:
            if i == n:
                return 0
            if k == 1:
                return (s[n] - s[i]) / (n - i)
            ans = 0
            for j in range(i + 1, n):
                ans = max(ans, (s[j] - s[i]) / (j - i) + dfs(j, k - 1))
            return ans

        n = len(nums)
        s = list(accumulate(nums, initial=0))
        return dfs(0, k)
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/0800-0899/0813.Largest%20Sum%20of%20Averages/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/0800-0899/0813.Largest%20Sum%20of%20Averages/Solution.py)*

</details>

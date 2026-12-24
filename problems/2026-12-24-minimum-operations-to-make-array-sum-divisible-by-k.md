# 3512. Minimum Operations to Make Array Sum Divisible by K

- **Date:** 2026-12-24
- **Difficulty:** Easy
- **Topics:** Array, Math
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)minimum-operations-to-make-array-sum-divisible-by-k/

## Problem Statement

You are given an integer array `nums` and an integer `k`. You can perform the following operation any number of times:

- Select an index `i` and replace `nums[i]` with `nums[i] - 1`.

Return the **minimum** number of operations required to make the sum of the array divisible by `k`.

**Example 1:**

**Input:** nums = [3,9,7], k = 5

**Output:** 4

**Explanation:**

- Perform 4 operations on `nums[1] = 9`. Now, `nums = [3, 5, 7]`.

- The sum is 15, which is divisible by 5.

**Example 2:**

**Input:** nums = [4,1,3], k = 4

**Output:** 0

**Explanation:**

- The sum is 8, which is already divisible by 4. Hence, no operations are needed.

**Example 3:**

**Input:** nums = [3,2], k = 6

**Output:** 5

**Explanation:**

- Perform 3 operations on `nums[0] = 3` and 2 operations on `nums[1] = 2`. Now, `nums = [0, 0]`.

- The sum is 0, which is divisible by 6.

**Constraints:**

- `1 <= nums.length <= 1000`

- `1 <= nums[i] <= 1000`

- `1 <= k <= 100`

## My Solution

```python
class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        return sum(nums) % k
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/3500-3599/3512.Minimum%20Operations%20to%20Make%20Array%20Sum%20Divisible%20by%20K/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/3500-3599/3512.Minimum%20Operations%20to%20Make%20Array%20Sum%20Divisible%20by%20K/Solution.py)*

</details>

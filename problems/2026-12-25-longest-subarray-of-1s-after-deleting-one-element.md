# 1493. Longest Subarray of 1's After Deleting One Element

- **Date:** 2026-12-25
- **Difficulty:** Medium
- **Topics:** Array, Dynamic Programming, Sliding Window
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)longest-subarray-of-1s-after-deleting-one-element/

## Problem Statement

You are given a binary array `nums`, you should delete **one** element from it.

Return the size of the **longest non-empty subarray** containing only 1's in the resulting array. Return 0 if there is no such **subarray**.

**Example 1:**

```
Input: nums = [1,1,0,1]
Output: 3
Explanation: After deleting the number in position 2, [1,1,1] contains 3 numbers with value of 1's.
```

**Example 2:**

```
Input: nums = [0,1,1,1,0,1,1,0,1]
Output: 5
Explanation: After deleting the number in position 4, [0,1,1,1,1,1,0,1] longest subarray with value of 1's is [1,1,1,1,1].
```

**Example 3:**

```
Input: nums = [1,1,1]
Output: 2
Explanation: You must delete one element.
```

**Constraints:**

- `1 <= nums.length <= 105`

- `nums[i]` is either 0 or 1.

## My Solution

```python
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        left = [0] * (n + 1)
        right = [0] * (n + 1)
        for i, x in enumerate(nums, 1):
            if x:
                left[i] = left[i - 1] + 1
        for i in range(n - 1, -1, -1):
            if nums[i]:
                right[i] = right[i + 1] + 1
        return max(left[i] + right[i + 1] for i in range(n))
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/1400-1499/1493.Longest%20Subarray%20of%201%27s%20After%20Deleting%20One%20Element/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/1400-1499/1493.Longest%20Subarray%20of%201%27s%20After%20Deleting%20One%20Element/Solution.py)*

</details>

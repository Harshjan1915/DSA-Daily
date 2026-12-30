# 453. Minimum Moves to Equal Array Elements

- **Date:** 2026-12-30
- **Difficulty:** Medium
- **Topics:** Array, Math
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)minimum-moves-to-equal-array-elements/

## Problem Statement

You are given an integer array `nums` of size `n`.

Return the **minimum** number of moves required to make all array elements **equal**.

In one move, you must increment `n - 1` elements of the array by 1.

**Example 1:**

```
Input: nums = [1,2,3]
Output: 3
Explanation: Only three moves are needed (remember each move increments two elements):
[1,2,3]  =>  [2,3,3]  =>  [3,4,3]  =>  [4,4,4]
```

**Example 2:**

```
Input: nums = [1,1,1]
Output: 0
```

**Constraints:**

- `n == nums.length`

- `1 <= nums.length <= 105`

- `-109 <= nums[i] <= 109`

- The answer is guaranteed to fit in a **32-bit** integer.

## My Solution

```python
class Solution:
    def minMoves(self, nums: list[int]) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def minMoves(self, nums: list[int]) -> int:
        return sum(nums) - min(nums) * len(nums)
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/0400-0499/0453.Minimum%20Moves%20to%20Equal%20Array%20Elements/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/0400-0499/0453.Minimum%20Moves%20to%20Equal%20Array%20Elements/Solution.py)*

</details>

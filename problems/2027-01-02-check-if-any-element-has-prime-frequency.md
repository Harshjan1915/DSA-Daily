# 3591. Check if Any Element Has Prime Frequency

- **Date:** 2027-01-02
- **Difficulty:** Easy
- **Topics:** Array, Hash Table, Math, Counting, Number Theory
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)check-if-any-element-has-prime-frequency/

## Problem Statement

You are given an integer array `nums`.

Return `true` if the frequency of any element of the array is **prime**, otherwise, return `false`.

The **frequency** of an element `x` is the number of times it occurs in the array.

A prime number is a natural number greater than 1 with only two factors, 1 and itself.

**Example 1:**

**Input:** nums = [1,2,3,4,5,4]

**Output:** true

**Explanation:**

4 has a frequency of two, which is a prime number.

**Example 2:**

**Input:** nums = [1,2,3,4,5]

**Output:** false

**Explanation:**

All elements have a frequency of one.

**Example 3:**

**Input:** nums = [2,2,2,4,4]

**Output:** true

**Explanation:**

Both 2 and 4 have a prime frequency.

**Constraints:**

- `1 <= nums.length <= 100`

- `0 <= nums[i] <= 100`

## My Solution

```python
class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def checkPrimeFrequency(self, nums: list[int]) -> bool:
        def is_prime(x: int) -> bool:
            if x < 2:
                return False
            return all(x % i for i in range(2, int(sqrt(x)) + 1))

        cnt = Counter(nums)
        return any(is_prime(x) for x in cnt.values())
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/3500-3599/3591.Check%20if%20Any%20Element%20Has%20Prime%20Frequency/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/3500-3599/3591.Check%20if%20Any%20Element%20Has%20Prime%20Frequency/Solution.py)*

</details>

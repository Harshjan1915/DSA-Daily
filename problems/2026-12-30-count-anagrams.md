# 2514. Count Anagrams

- **Date:** 2026-12-30
- **Difficulty:** Hard
- **Topics:** Hash Table, Math, String, Combinatorics, Counting, Fermat's Little Theorem
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)count-anagrams/

## Problem Statement

You are given a string `s` containing one or more words. Every consecutive pair of words is separated by a single space `' '`.

A string `t` is an **anagram** of string `s` if the `ith` word of `t` is a **permutation** of the `ith` word of `s`.

- For example, `"acb dfe"` is an anagram of `"abc def"`, but `"def cab"` and `"adc bef"` are not.

Return the number of **distinct anagrams** of `s`. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: s = "too hot"
Output: 18
Explanation: Some of the anagrams of the given string are "too hot", "oot hot", "oto toh", "too toh", and "too oht".
```

**Example 2:**

```
Input: s = "aa"
Output: 1
Explanation: There is only one anagram possible for the given string.
```

**Constraints:**

- `1 <= s.length <= 105`

- `s` consists of lowercase English letters and spaces `' '`.

- There is single space between consecutive words.

## My Solution

```python
class Solution:
    def countAnagrams(self, s: str) -> int:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def countAnagrams(self, s: str) -> int:
        mod = 10**9 + 7
        ans = mul = 1
        for w in s.split():
            cnt = Counter()
            for i, c in enumerate(w, 1):
                cnt[c] += 1
                mul = mul * cnt[c] % mod
                ans = ans * i % mod
        return ans * pow(mul, -1, mod) % mod
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/2500-2599/2514.Count%20Anagrams/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/2500-2599/2514.Count%20Anagrams/Solution.py)*

</details>

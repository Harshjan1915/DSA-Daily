# 1233. Remove Sub-Folders from the Filesystem

- **Date:** 2026-12-29
- **Difficulty:** Medium
- **Topics:** Array, String, Depth-First Search, Trie
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)remove-sub-folders-from-the-filesystem/

## Problem Statement

Given a list of folders `folder`, return the folders after removing all **sub-folders** in those folders. You may return the answer in **any order**.

If a `folder[i]` is located within another `folder[j]`, it is called a **sub-folder** of it. A sub-folder of `folder[j]` must start with `folder[j]`, followed by a `"/"`. For example, `"/a/b"` is a sub-folder of `"/a"`, but `"/b"` is not a sub-folder of `"/a/b/c"`.

The format of a path is one or more concatenated strings of the form: `'/'` followed by one or more lowercase English letters.

- For example, `"/leetcode"` and `"/leetcode/problems"` are valid paths while an empty string and `"/"` are not.

**Example 1:**

```
Input: folder = ["/a","/a/b","/c/d","/c/d/e","/c/f"]
Output: ["/a","/c/d","/c/f"]
Explanation: Folders "/a/b" is a subfolder of "/a" and "/c/d/e" is inside of folder "/c/d" in our filesystem.
```

**Example 2:**

```
Input: folder = ["/a","/a/b/c","/a/b/d"]
Output: ["/a"]
Explanation: Folders "/a/b/c" and "/a/b/d" will be removed because they are subfolders of "/a".
```

**Example 3:**

```
Input: folder = ["/a/b/c","/a/b/ca","/a/b/d"]
Output: ["/a/b/c","/a/b/ca","/a/b/d"]
```

**Constraints:**

- `1 <= folder.length <= 4 * 104`

- `2 <= folder[i].length <= 100`

- `folder[i]` contains only lowercase letters and `'/'`.

- `folder[i]` always starts with the character `'/'`.

- Each folder name is **unique**.

## My Solution

```python
class Solution:
    def removeSubfolders(self, folder: list[str]) -> list[str]:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def removeSubfolders(self, folder: list[str]) -> list[str]:
        folder.sort()
        ans = [folder[0]]
        for f in folder[1:]:
            m, n = len(ans[-1]), len(f)
            if m >= n or not (ans[-1] == f[:m] and f[m] == '/'):
                ans.append(f)
        return ans
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/1200-1299/1233.Remove%20Sub-Folders%20from%20the%20Filesystem/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/1200-1299/1233.Remove%20Sub-Folders%20from%20the%20Filesystem/Solution.py)*

</details>

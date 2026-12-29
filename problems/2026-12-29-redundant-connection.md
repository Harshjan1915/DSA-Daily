# 684. Redundant Connection

- **Date:** 2026-12-29
- **Difficulty:** Medium
- **Topics:** Depth-First Search, Breadth-First Search, Union-Find, Graph Theory
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)redundant-connection/

## Problem Statement

In this problem, a tree is an **undirected graph** that is connected and has no cycles.

You are given a graph that started as a tree with `n` nodes labeled from `1` to `n`, with one additional edge added. The added edge has two **different** vertices chosen from `1` to `n`, and was not an edge that already existed. The graph is represented as an array `edges` of length `n` where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the graph.

Return an edge that can be removed so that the resulting graph is a tree of `n` nodes. If there are multiple answers, return the answer that occurs last in the input.

**Example 1:**

```
Input: edges = [[1,2],[1,3],[2,3]]
Output: [2,3]
```

**Example 2:**

```
Input: edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]
Output: [1,4]
```

**Constraints:**

- `n == edges.length`

- `3 <= n <= 1000`

- `edges[i].length == 2`

- `1 <= ai < bi <= edges.length`

- `ai != bi`

- There are no repeated edges.

- The given graph is connected.

## My Solution

```python
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        def find(x: int) -> int:
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        p = list(range(len(edges)))
        for a, b in edges:
            pa, pb = find(a - 1), find(b - 1)
            if pa == pb:
                return [a, b]
            p[pa] = pb
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/0600-0699/0684.Redundant%20Connection/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/0600-0699/0684.Redundant%20Connection/Solution.py)*

</details>

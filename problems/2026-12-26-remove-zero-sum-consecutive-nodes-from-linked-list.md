# 1171. Remove Zero Sum Consecutive Nodes from Linked List

- **Date:** 2026-12-26
- **Difficulty:** Medium
- **Topics:** Hash Table, Linked List
- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/)remove-zero-sum-consecutive-nodes-from-linked-list/

## Problem Statement

Given the `head` of a linked list, we repeatedly delete consecutive sequences of nodes that sum to `0` until there are no such sequences.

After doing so, return the head of the final linked list.  You may return any such answer.

(Note that in the examples below, all sequences are serializations of `ListNode` objects.)

**Example 1:**

```
Input: head = [1,2,-3,3,1]
Output: [3,1]
Note: The answer [1,2,1] would also be accepted.
```

**Example 2:**

```
Input: head = [1,2,3,-3,4]
Output: [1,2,4]
```

**Example 3:**

```
Input: head = [1,2,3,-3,-2]
Output: [1]
```

**Constraints:**

- The given linked list will contain between `1` and `1000` nodes.

- Each node in the linked list has `-1000 <= node.val <= 1000`.

## My Solution

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeZeroSumSublists(self, head: ListNode | None) -> ListNode | None:
```

## Complexity Analysis

- **Time Complexity:** O(?)
- **Space Complexity:** O(?)

## Reference Solution (Python)

<details>
<summary>Click to reveal solution</summary>

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeZeroSumSublists(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        last = {}
        s, cur = 0, dummy
        while cur:
            s += cur.val
            last[s] = cur
            cur = cur.next
        s, cur = 0, dummy
        while cur:
            s += cur.val
            cur.next = last[s].next
            cur = cur.next
        return dummy.next
```

*Source: [https://github.com/doocs/leetcode/blob/main/solution/1100-1199/1171.Remove%20Zero%20Sum%20Consecutive%20Nodes%20from%20Linked%20List/Solution.py](https://github.com/doocs/leetcode/blob/main/solution/1100-1199/1171.Remove%20Zero%20Sum%20Consecutive%20Nodes%20from%20Linked%20List/Solution.py)*

</details>

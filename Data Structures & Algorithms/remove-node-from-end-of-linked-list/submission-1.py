
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        sentinel = ListNode(0,head)
        tail = head.next
        tail_gap = sentinel
        for i in range(n-1):
            tail = tail.next
            
        while tail:
            tail_gap = tail_gap.next
            tail = tail.next
        tail_gap.next = tail_gap.next.next
        return sentinel.next
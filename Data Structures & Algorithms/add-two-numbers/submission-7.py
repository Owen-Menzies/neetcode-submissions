# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        zero_node = ListNode(0)
        tail = head
        carry = 0
        while l1 or l2 or carry:
            l1 = (l1 if l1 is not None else zero_node)
            l2 = (l2 if l2 is not None else zero_node)
            val = l1.val + l2.val + carry
            carry = val//10
            tail.next = ListNode(val%10)
            tail = tail.next
            l1 = l1.next
            l2 = l2.next
        return head.next

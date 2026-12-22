class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        elif list2 is None: return list1
        if list1.val > list2.val:
            list2, list1 = list1, list2
        head = list1
        list1 = list1.next
        current_head = head
        while list1 != None:
            if list2 == None:
                current_head.next = list1
                return head

            elif list1.val < list2.val:
                current_head.next = list1
                current_head = list1
                list1 = current_head.next

            else:
                current_head.next = list2
                current_head = list2
                list2 = current_head.next

        current_head.next = list2
        return head
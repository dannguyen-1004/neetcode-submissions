# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        currL1 = l1
        currL2 = l2
        currRes = res

        remainder = 0
        while currL1 or currL2 or remainder:
            val1 = currL1.val if currL1 else 0
            val2 = currL2.val if currL2 else 0
            total = val1 + val2 + remainder
            remainder = 0
            if total > 9:
                remainder = 1
                total %= 10

            currRes.next = ListNode(total)

            if currL1:
                currL1 = currL1.next

            if currL2:
                currL2 = currL2.next

            currRes = currRes.next
        
        return res.next
            
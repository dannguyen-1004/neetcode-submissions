# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur = head
        size = 0

        while cur is not None:
            cur = cur.next
            size += 1
        
        cur = head
        remainder = size - n

        if remainder == 0:
            return head.next

        while remainder > 0:
            if remainder == 1:
                cur.next = cur.next.next
                break
            else:
                cur = cur.next
                remainder -= 1
        
        return head
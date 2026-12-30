# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        count = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next
        second_curr = dummy
        for _ in range(count - n):
            second_curr = second_curr.next
        second_curr.next = second_curr.next.next
        return dummy.next
        
        
        
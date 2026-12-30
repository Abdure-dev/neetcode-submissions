"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr = head
        OldtoCopy = {None:None}
        while curr:
            OldtoCopy[curr] = Node(curr.val)
            curr = curr.next
        curr = head
        while curr:
            copy = OldtoCopy[curr]
            copy.next = OldtoCopy[curr.next]
            copy.random = OldtoCopy[curr.random]
            curr = curr.next
        return OldtoCopy[head]

        
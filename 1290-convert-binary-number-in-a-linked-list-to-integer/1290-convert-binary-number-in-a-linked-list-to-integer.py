# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        p=""
        x=head
        while x is not None:
            p+=str(x.val)
            x=x.next
        return int(p,2)
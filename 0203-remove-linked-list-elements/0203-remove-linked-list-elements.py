# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        p=[]
        x=head
        while (x!=None):
            if x.val!=val:
                p.append(x.val)
            x=x.next
        if not p:
            return None
        h=ListNode(p[0])
        c=h
        for i in range(1,len(p)):
            c.next=ListNode(p[i])
            c=c.next
        return h
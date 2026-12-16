# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        h=[]
        l=[]
        temp=head
        while temp is not None:
            h.append(temp)
            temp=temp.next
        for i in h:
            if i.val<x:
                l.append(i.val)
        for j in h:
            if j.val>=x:
                l.append(j.val)
        dummy=ListNode()
        curr=dummy
        for i in l:
            curr.next=ListNode(i)
            curr=curr.next
        head=dummy.next
        return head
        
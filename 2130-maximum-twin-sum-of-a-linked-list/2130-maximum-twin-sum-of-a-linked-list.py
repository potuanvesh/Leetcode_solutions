# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        if head is None and head.next is None:
            return None
        d=[]
        a=[]
        temp=head
        while temp is not None:
            d.append(temp.val)
            temp=temp.next
        i=0
        j=len(d)-1
        while i<=j:
            a.append(sum([d[i],d[j]]))
            i+=1
            j-=1
        return max(a)
        
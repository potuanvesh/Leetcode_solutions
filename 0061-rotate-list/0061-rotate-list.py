class Solution:
    def rotateRight(self, head, k):
        if head is None or head.next is None:
            return head

        d = []
        temp = head

        while temp:
            d.append(temp)
            temp = temp.next

        n = len(d)
        k = k % n

        d = d[-k:] + d[:-k]

        dummy = ListNode()
        curr = dummy

        for i in d:
            curr.next = i
            curr = curr.next

        curr.next = None

        return dummy.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        groupPrv = dummy

        while True:
            kth = self.getKth(groupPrv , k)

            if not kth:
                break
            groupnxt = kth.next

            prv, curr = kth.next, groupPrv.next

            while curr != groupnxt:
                temp = curr.next
                curr.next = prv
                prv = curr
                curr = temp

            tmp = groupPrv.next
            groupPrv.next = kth
            groupPrv = tmp
        return dummy.next

    def getKth(self, curr , k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr
        
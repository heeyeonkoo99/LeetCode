# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

        dummy=ListNode(0)
        curr=dummy
        left=0
        while l1 or l2:
            v1=l1.val if l1 else 0
            v2=l2.val if l2 else 0
            total=v1+v2+left
            left=total//10
            curr.next=ListNode(total%10)
            if l1:
                l1=l1.next
            if l2:
                l2=l2.next
            curr=curr.next
        if left:
            curr.next=ListNode(left)


        return dummy.next
        
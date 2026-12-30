# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        if(not head or not head.next):
            return head
        pre=None
        cur=head
        nex=head.next
        while(cur):
            nex=cur.next
            cur.next=pre
            pre=cur
            cur=nex
        return pre

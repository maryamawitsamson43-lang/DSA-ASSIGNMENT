# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        slow=head
        fast=head
        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
        
        pre=None
        cur=slow
        
        while(cur):
            nex=cur.next
            cur.next=pre
            pre=cur
            cur=nex
        
        first=head
        max_sum=float('-inf')
        while(pre):
            max_sum=max(pre.val+first.val,max_sum)
            pre=pre.next
            first=first.next
        return max_sum
        

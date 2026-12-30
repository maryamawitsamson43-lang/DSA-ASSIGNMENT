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

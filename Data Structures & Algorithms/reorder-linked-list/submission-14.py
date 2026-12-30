# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
#next solve we doing this in recurison
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head 
        if slow.next == None:
            return None
        while fast.next and fast.next.next:
            slow=slow.next
            fast= fast.next.next
        if fast.next:
            fast=fast.next
        prev= None
        rev= slow.next

        slow.next = None
        while rev and rev.next !=None:
            temp = rev.next
            rev.next = prev
            prev=rev
            rev= temp
        rev.next = prev
        cur= head 
        carry=rev
        while cur and rev:
            temp=cur.next 
            cur.next= rev
            tempRev = rev.next
            rev.next= temp
            cur= temp
            rev= tempRev
            carry=rev
        if carry:
            cur.next= carry
         #   carry=None

        return None


        

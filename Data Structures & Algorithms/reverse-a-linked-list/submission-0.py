# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current=head
        current1=head
        data=[]
        while current is not None:
            data.append(current.val)
            current=current.next
        i=len(data)-1
        while current1 is not None:
            current1.val=data[i]
            current1=current1.next
            i-=1
        return head

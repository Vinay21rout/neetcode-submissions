# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        seen = set()
        dummy = ListNode(0, head)
        prev = dummy
        cur = head

        while cur:
            if cur.val not in seen:
                seen.add(cur.val)
                prev = cur
                cur = cur.next
            else:
                prev.next = cur.next
                cur = cur.next

        return dummy.next

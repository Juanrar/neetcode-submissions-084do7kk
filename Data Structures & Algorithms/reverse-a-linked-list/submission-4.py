# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curl = head

        while curl:
            post = curl.next
            curl.next = prev
            prev = curl
            curl = post
        
        return prev
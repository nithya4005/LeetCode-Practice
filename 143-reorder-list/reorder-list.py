# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """

        fast = head.next
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        front = slow.next
        middle = None
        back = None
        slow.next = None

        while front:
            middle = front
            front = front.next
            middle.next = back
            back = middle

        head1 = head
        head2 = middle

        while head2:
            head1Next = head1.next 
            head2Next = head2.next 
            head2.next = head1.next 
            head1.next = head2
            head2 = head2Next
            head1 = head1Next

        return head
            

        
        
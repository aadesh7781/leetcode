class Solution:
    def removeElements(self, head, val):

        while head is not None and head.val == val:
            head = head.next

        curr = head

        while curr is not None and curr.next is not None:

            if curr.next.val == val:
                curr.next = curr.next.next

            else:
                curr = curr.next

        return head
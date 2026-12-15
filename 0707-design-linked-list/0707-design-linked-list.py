class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    # Get value at index
    def get(self, index: int) -> int:

        if index < 0 or index >= self.size:
            return -1

        curr = self.head

        for i in range(index):
            curr = curr.next

        return curr.data

    # Insert at beginning
    def addAtHead(self, val: int) -> None:

        node = Node(val)

        node.next = self.head
        self.head = node

        self.size += 1

    # Insert at end
    def addAtTail(self, val: int) -> None:

        node = Node(val)

        if self.head is None:
            self.head = node

        else:
            curr = self.head

            while curr.next is not None:
                curr = curr.next

            curr.next = node

        self.size += 1

    # Insert at specific index
    def addAtIndex(self, index: int, val: int) -> None:

        if index > self.size:
            return

        if index <= 0:
            self.addAtHead(val)
            return

        node = Node(val)

        curr = self.head

        for i in range(index - 1):
            curr = curr.next

        node.next = curr.next
        curr.next = node

        self.size += 1

    # Delete at specific index
    def deleteAtIndex(self, index: int) -> None:

        if index < 0 or index >= self.size:
            return

        if index == 0:
            self.head = self.head.next

        else:
            curr = self.head

            for i in range(index - 1):
                curr = curr.next

            curr.next = curr.next.next

        self.size -= 1
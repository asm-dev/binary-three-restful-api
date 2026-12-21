"""Singly linked list with a tail pointer (O(1) append)."""


class Node:
    def __init__(self, id, data):
        self.id = id
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_new_node(self, id, data):
        new_node = Node(id, data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def find(self, id):
        current = self.head
        while current:
            if current.id == id:
                return current.data
            current = current.next
        return None

    def update(self, id, data):
        """Replace the data of an existing node in place, keeping its position."""
        current = self.head
        while current:
            if current.id == id:
                current.data = data
                return True
            current = current.next
        return False

    def delete(self, id):
        previous, current = None, self.head
        while current:
            if current.id == id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                return True
            previous, current = current, current.next
        return False

    def list_all(self):
        items, current = [], self.head
        while current:
            items.append({"id": current.id, "data": current.data})
            current = current.next
        return items

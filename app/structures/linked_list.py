class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None # Next node in the list

class LinkedList:
    def __init__(self):
        self.head = None # First node
        self.tail = None # Last node: allows appending in O(1) without walking the whole list
        self.size = 0

    def __len__(self):
        return self.size

    def append(self, key, value):
        new_node = Node(key, value)
        if self.head is None: # Empty list: the new node is both the first and the last
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node
        self.size += 1

    def find(self, key):
        current = self.head
        while current is not None: # Linear search: O(n)
            if current.key == key:
                return current.value
            current = current.next
        return None

    def remove(self, key):
        previous = None
        current = self.head
        while current is not None:
            if current.key == key:
                if previous is None: # Removing the first node
                    self.head = current.next
                else:
                    previous.next = current.next # Skip the removed node
                if current is self.tail: # Removing the last node
                    self.tail = previous
                self.size -= 1
                return True
            previous = current
            current = current.next
        return False

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

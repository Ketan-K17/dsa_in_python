class Node:
    def __init__(self, data):
        self.data = data
        self.next_node = None
        self.previous_node = None


class DoublyLinkedList:
    def __init__(self, head=None, tail=None):
        self.head = head
        self.tail = tail

    def print_list(self):
        current = self.head

        while current is not None:
            print(current.data, end=" ")
            current = current.next_node

    # exercise q2
    def print_list_reverse(self):
        current = self.tail

        while current is not None:
            print(current.data, end=" ")
            current = current.previous_node

    def read(self, index):
        current = self.head
        id = 0
        while id < index:
            current = current.next_node
            id += 1

            if not current:
                return None

        return current.data

    def search(self, value):
        current = self.head
        id = 0
        while current is not None:
            if current.data == value:
                return id

            current = current.next_node
            id += 1

        return -1

    # append() is easier with dll
    def append(self, value):
        newnode = Node(value)

        if not self.head:
            self.head = newnode
            self.tail = newnode
        else:
            newnode.previous_node = self.tail
            self.tail.next_node = newnode
            self.tail = newnode

    # dll's are perfect for Queues. Let's implement a pop_head() method for removal. append already takes care of insertion
    def pop_head(self):
        head = self.head
        head_next = self.head.next_node
        head_next.previous_node = None
        head.next_node = None
        self.head = head_next
        return head

    def insert(self, value, index):
        newnode = Node(value)

        if index <= 0:
            newnode.next_node = self.head
            self.head = newnode

        else:
            id = 0
            current = self.head
            while id < index - 1:
                if current.next_node:
                    current = current.next_node
                else:
                    break
                id += 1

            newnode.next_node = current.next_node
            current.next_node = newnode

    def delete(self, index):
        if index <= 0:
            self.head = self.head.next_node

        else:
            id = 0
            current = self.head
            while id < index - 1:
                if current.next_node:
                    current = current.next_node
                else:
                    break
                id += 1

            current.next_node = current.next_node.next_node


class Queue:
    def __init__(self):
        self.data = DoublyLinkedList()

    def enqueue(self, value):
        self.data.append(value)

    def dequeue(self):
        dequeued_node = self.data.pop_head()
        return dequeued_node.data

    def read(self):
        if not self.data.head:
            return None
        return self.data.head.data

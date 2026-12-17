class Node:
    def __init__(self, data):
        self.data = data
        self.next_node = None


class LinkedList:
    def __init__(self, head):
        self.head = head

    # exercise q1
    def print_list(self):
        current = self.head

        while current is not None:
            print(current.data, end=" ")
            current = current.next_node

    # exercise q3
    def find_last_element(self):
        current = self.head

        while current.next_node is not None:
            current = current.next_node

        return current.data

    # exercise q4
    def reverse_list(self):
        prev = None
        curr = self.head
        next = curr.next_node

        while next is not None:
            curr.next_node = prev

            prev = curr
            curr = next
            next = next.next_node

        curr.next_node = prev
        self.head = curr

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


def main():
    node1 = Node("once")
    node2 = Node("upon")
    node3 = Node("a")
    node4 = Node("time")

    node1.next_node = node2
    node2.next_node = node3
    node3.next_node = node4

    ll = LinkedList(node1)

    # print(ll.read(3))
    # print(ll.search("ketan"))

    # ll.insert("ketan", 0)
    # ll.print_list()
    # print()
    # ll.delete(0)
    ll.print_list()
    print()
    ll.reverse_list()
    ll.print_list()


main()

class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def max(self, node):
        current = node
        while current.right:
            current = current.right

        return current.data


def main():
    pass


main()

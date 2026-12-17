class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.data = value
        self.left = left
        self.right = right


class BST:
    def __init__(self, root):
        self.root = root

    # search using loops
    def search(self, target):
        current = self.root
        while current:
            if current.data == target:
                return current

            elif current.data > target:
                current = current.left

            else:
                current = current.right

        return None

    # search using recursion
    def rec_search(self, target, node):
        if not node:
            return None

        if node.data == target:
            return node

        elif node.data > target:
            return self.rec_search(target, node.left)

        else:
            return self.rec_search(target, node.right)

    # insert using loops
    def insert(self, value):
        newnode = TreeNode(value)

        if not self.root:
            self.root = newnode

        else:
            current = self.root
            prev = current
            while current:
                prev = current
                if current.data == value:
                    print("value already exists!")
                    return False

                elif current.data > value:
                    current = current.left

                else:
                    current = current.right

            if value > prev.data:
                prev.right = newnode
            else:
                prev.left = newnode
            return True

    # insert using recursion
    def rec_insert(self, value, node):
        if value == node.data:
            print("value exists!")
            return None

        if value < node.data:
            if not node.left:
                node.left = TreeNode(value)
            else:
                self.rec_insert(value, node.left)

        elif value > node.data:
            if not node.right:
                node.right = TreeNode(value)
            else:
                self.rec_insert(value, node.right)

    # deletion using loops (the recursive way is complicated so we won't cover it)
    def delete(self, target, node):
        # 2-pointer approach, kinda
        current = node
        prev = None
        node_to_delete = None

        # search for node to delete
        while current:
            if current.data == target:
                node_to_delete = current
                break

            else:
                prev = current
                if target < current.data:
                    current = current.left
                elif target > current.data:
                    current = current.right

        # if search empty, nothing to delete
        if not node_to_delete:
            return None

        # replace with successor with both children present.
        if node_to_delete.left and node_to_delete.right:
            self.replace_with_successor(node_to_delete)

        # if 0 / 1 present, delete and put child where deleted node was
        else:
            child_of_deleted_node = node_to_delete.left or node_to_delete.right

            # node to delete is root, with 0/1 child
            if not prev:
                node_to_delete.data = child_of_deleted_node.data
                node_to_delete.left = child_of_deleted_node.left
                node_to_delete.right = child_of_deleted_node.right

            # node to delete is parent's left
            elif node_to_delete == prev.left:
                prev.left = child_of_deleted_node

            # node to delete is parent's right
            elif node_to_delete == prev.right:
                prev.right = child_of_deleted_node

        return node_to_delete

    def replace_with_successor(self, node_to_delete):
        successor = node_to_delete.right

        if not successor.left:
            node_to_delete.data = successor.data
            node_to_delete.right = successor.right
            return None

        else:
            # keep going left till you can't anymore.
            while successor.left:
                prev = successor
                successor = successor.left

            # when the successor still has a right, that right takes successor's place.
            if successor.right:
                successor = successor.right

            else:
                prev.left = None

            node_to_delete.data = successor.data
            return successor

    def inorder_traverse(self, node):
        if not node:
            return

        self.inorder_traverse(node.left)
        print(node.data, end=" ")
        self.inorder_traverse(node.right)


def main():
    node1 = TreeNode(17)
    node2 = TreeNode(34)

    root = TreeNode(20, node1, node2)
    tree = BST(root)

    # if tree.rec_search(51, tree.root):
    #     print("found!")
    # else:
    #     print("not found!")

    if tree.insert(20):
        print("inserted!")
    else:
        print("duplicate found during insertion!")

    tree.inorder_traverse(tree.root)


main()

# quick ref on heap properties
#
# 1. conditions for heap: a. every node has higher priority than descendant (root thus has highest priority), b. tree is complete (all levels need to be complete except bottom level which may have empty spots but only at the extreme right)
#
# 2. used as data structure for priority queues, since it has great insert and delete performance. Search operations are poor on heaps and are thus not implemented usually for heaps.
#
# 3. heaps have a 'last-node problem'. Difficult to locate the last-node, which is necessary for insertion / deletion. Hence, heaps are actually implemented as using arrays.
#
# 4. left child in array-heap: 2*id + 1, right: 2*id + 2, parent: (id-1)//2
#
# 5. if id is odd, it's a left child, if even, right child. if 0, root.


class Heap:
    def __init__(self):
        self.data = []

    def root(self):
        return self.data[0]

    def last_node(self):
        return self.data[-1]

    def left_id(self, id):
        return 2 * id + 1

    def right_id(self, id):
        return 2 * id + 2

    def parent_id(self, id):
        return (id - 1) // 2

    def insert(self, value):
        data = self.data  # to remove all the self.data mess
        # add it as last-node
        data.append(value)

        # trickle the node upwards
        i = len(data) - 1
        while i > 0 and data[i] > data[self.parent_id(i)]:
            prev_id = self.parent_id(i)
            data[i], data[prev_id] = data[prev_id], data[i]
            i = prev_id

    def pop(self):
        pass

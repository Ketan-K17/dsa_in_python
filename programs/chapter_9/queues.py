class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, element):
        self.data.append(element)

    def dequeue(self):
        if len(self.data) > 0:
            return self.data.pop(0)
        else:
            return None

    # using pop(0) seemed too convenient.
    def manual_dequeue(self):
        if len(self.data) > 0:
            ele = self.data[0]
            for i in range(len(self.data) - 1):
                self.data[i] = self.data[i + 1]
            self.data.pop()

            return ele
        else:
            return None

    # list splicing man... meko python ka kuchhhh nahi aata
    def pythonic_dequeue(self):
        ele = None
        if self.data:
            ele = self.data[0]
            self.data = self.data[1:]

        return ele

    def read(self):
        if len(self.data) > 0:
            return self.data[-1]
        else:
            return None

    def empty(self):
        return len(self.data) == 0

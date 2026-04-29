from node import Node
class Stack():
    def __init__(self):
        self.top = None

    def push(self, data):
        temp = Node(data)
        temp.next = self.top
        self.top = temp

    def pop(self):
        if self.top is None:
            print("Empty Stack")
        else:
            temp = self.top
            self.top = self.top.next
            return temp.data        
    def __str__(self):
        string = "\tClosed tickets\n"
        traverser = self.top
        while traverser is not None:
            string += "\t" + (traverser.data) + "\n"
            traverser = traverser.next        
        return string

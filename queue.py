from node import Node
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
    def enqueue(self,data):
        temp = Node(data)
        if self.rear is None:
            self.rear = self.front = temp
        else:
            self.rear.next = temp
            self.rear = temp
        print("Ticket opened!")
    def dequeue(self):
        if self.front is None:
            print("Empty queue")
        else:
            temp = self.front
            self.front = temp.next
            print("Ticket closed!")
            return temp.data
    def __str__(self):
        string = "\tOpen tickets\n"
        traverser = self.front
        while traverser is not None:
            string += "\t" + (traverser.data) + "\n"
            traverser = traverser.next        
        return string

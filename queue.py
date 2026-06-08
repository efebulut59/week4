class Queue:
    def __init__(self, size):
        self.size = size
        self.array = [0] * size  
        self.front = 0
        self.rear = 0

    def is_full(self):
        return (self.rear + 1) % self.size == self.front
    
    def is_empty(self):
        return self.front == self.rear 
     
    def enqueue(self, new_element):
        if not self.is_full():
            self.array[self.rear] = new_element
            self.rear = (self.rear + 1) % self.size
        else:
            print("Queue is full")

    def dequeue(self):
        if not self.is_empty():
            result = self.array[self.front]
            self.front = (self.front + 1) % self.size
            return result
        else:
            print("Queue is empty")
          
q = Queue(8)
q.enqueue('N')
q.enqueue('A')      
q.enqueue('H')
q.enqueue('R')
q.enqueue('I')
q.enqueue('M')
q.enqueue('E')

class Stack:
    def __init__(self, size): 
        self.size = size
        self.array = [0] * size 
        self.top = 0

    def push(self, x):
        if self.top < self.size: 
            self.array[self.top] = x
            self.top += 1
        else:
            print("Stack is full")

    def pop(self):
        if self.top == 0:
            raise IndexError("pop from empty stack")
        self.top -= 1
        return self.array[self.top]

st = Stack(7)
while  (not q.is_empty())   :
    st.push(q.dequeue())


while (st.top > 0):
    print(st.pop())




 



# Stacks with Python
# A stack is a linear data structure that follows the Last-In-First-Out (LIFO) principle.
# A stack is a data structure that can hold many elements, and the last element added is the first one to be removed.
# Basic operations we can do on a stack are:
    # -Push: Adds a new element on the stack.
    # -Pop: Removes and returns the top element from the stack.
    # -Peek: Returns the top (last) element on the stack.
    # -isEmpty: Checks if the stack is empty.
    # -Size: Finds the number of elements in the stack.
    
# Stack Implementation using Python Lists
x = [5, 6, 2, 9, 3, 8, 4, 2]

# Using a Python list as a stack
stack = []

# Push
stack.append("A")
stack.append("B")
stack.append("C")
stack.append("D")
print(f"Stack: {stack}")

# Peek
topElement = stack[-1]
print(f"Peek: {topElement}")

# Pop
poppedElement = stack.pop()
print(f"Pop: {poppedElement}")

# isEmpty
isEmpty = not bool(stack)
print(f"isEmpty: {isEmpty}")

# Size
print(f"Size: {len(stack)}")

# Creating a stack using class:
class Stack:
    def __init__(self):
        self.stack = []
    
    def push(self,element):
        self.stack.append(element)
    
    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        
        return self.stack.pop()
    
    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.stack[-1]
    
    def isEmpty(self):
        return len(self.stack) == 0
    
    def size(self):
        return len(self.stack)
    
myStack = Stack()

myStack.push('A')
myStack.push('B')
myStack.push('C')

print("Stack: ", myStack.stack)
print("Pop: ", myStack.pop())
print("Stack after Pop: ", myStack.stack)
print("Peek: ", myStack.peek())
print("isEmpty: ", myStack.isEmpty())
print("Size: ", myStack.size())
        
    
# Stack Implementation using Linked Lists
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
    
class Stack:
    def __init__(self):
        self.head = None
        self.size = 0
        
    def push(self, value):
        new_node = Node(value)
        if self.head:
            new_node.next = self.head
        self.head = new_node
        self.size += 1
        
    def pop(self):
        if self.isEmpty():
            return "Stack is Empty."
        
        popped_node = self.head
        self.head = self.head.next
        self.size -= 1
        
        return popped_node.value
    
    def peek(self):
        if self.isEmpty():
            return "Stack is Empty."
        
        return self.head.value
    
    def isEmpty(self):
        return self.size == 0
    
    def stackSize(self):
        return self.size
    
    def traverseAndPrint(self):
        currentNode = self.head
        
        while currentNode:
            print(currentNode.value, end=" -> ")
            currentNode = currentNode.next
            
        print()
        
myStack = Stack()
myStack.push('A')
myStack.push('B')
myStack.push('C')

print("LinkedList: ", end="")
myStack.traverseAndPrint()
print("Peek: ", myStack.peek())
print("Pop: ", myStack.pop())
print("LinkedList after Pop: ", end="")
myStack.traverseAndPrint()
print("isEmpty: ", myStack.isEmpty())
print("Size: ", myStack.stackSize())


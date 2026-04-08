class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 

class LinkedList:
    def __init__(self):
        self.head = None 

    def traverse(self):
        temp = self.head 
        while temp:
            print(temp.data, end = " -> ")
            temp = temp.next
        print("None") 

    def insert_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node 

    def insert_end(self,data):
        new_node = Node(data)
        new_node.next = None 

        if self.head is None:
            self.head = new_node
            return 
        
        temp = self.head 
        while temp.next:
            temp = temp.next 

        temp.next = new_node 

    def delete_first(self):
        if self.head is None:
            print("List is empty")
            return 
        
        self.head = self.head.next 

    def delete_last(self):
        if self.head is None:
            print("List is empty")
            return 
        
        if self.head.next is None:
            self.head = None
            return 
        
        temp = self.head 
        while temp.next.next:
            temp = temp.next 

        temp.next = None 

a1 = LinkedList()
a1.insert_end(10)
a1.insert_end(20)
a1.insert_end(30)

print("Original List: ")
a1.traverse()

a1.insert_begin(5)
print("After inserting 5 at the beginning: ")
a1.traverse()

a1.insert_end(40)
print("After inserting 40 at the end: ")
a1.traverse()

a1.delete_first()
print("After deleting the first node: ")
a1.traverse()

a1.delete_last()
print("After deleting the last node: ")
a1.traverse()

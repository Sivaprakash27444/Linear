class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

n1 = Node(5)
n2 = Node(9)
n3 = Node(4)
n4 = Node(8)
n5 = Node(2)
n6 = Node(7)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5
n5.next = n6

head = n1
tail = n6

temp = head
while temp:
    print(temp.data)
    temp = temp.next
count = 0
temp = head
while temp:
    count += 1
    temp = temp.next

print("Length: ", count)
print("Head: ", head.data)
print("Tail: ", tail.data) 
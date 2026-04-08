class DoublyLinkedList:
    def delete_end(self):
        while temp.next:
            temp = temp.next

        temp.prev.next = None

    def display_forward(self):
        temp = self.head
        while temp:
            print(temp.data, end = " <-> ")
            temp = temp.next
        print("None")

    def display_backward(self):
        temp = self.head
        while temp.next:
            temp = temp.next
        while temp:
            print(temp.data, end = " <-> ")
            temp = temp.prev
        print("None")
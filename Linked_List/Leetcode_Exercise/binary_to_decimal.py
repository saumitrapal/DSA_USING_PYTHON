class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
            
    def binary_to_decimal(self):
        num = 0
        current = self.head
        while current is not None:
            num = 2 * num + current.value
            current = current.next
        return num
    
    
my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)
print(my_linked_list.binary_to_decimal())

my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)
my_linked_list.append(1)
print(my_linked_list.binary_to_decimal())
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.length = 1

    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.length += 1

    def print_list(self):
        values = []
        temp = self.head
        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next
        print(" -> ".join(values) if values else "empty list")

    def reverse_between(self, start_index, end_index):
        dummy_node = Node(0)
        dummy_node.next = self.head
        previous_node = dummy_node
        
        for _ in range(start_index):
            previous_node = previous_node.next
        current_node = previous_node.next
        # print("before: ", previous_node.value, "after: ", current_node.value)
        
        for _ in range(end_index - start_index):
            node_to_move = current_node.next
            current_node.next = node_to_move.next
            node_to_move.next = previous_node.next
            previous_node.next = node_to_move            
        self.head = dummy_node.next

# 1 -> 2 -> 3 -> 4 -> 5,  reverse indexes 2 to 4
my_linked_list = LinkedList(1)
for value in [2, 3, 4, 5]:
    my_linked_list.append(value)

my_linked_list.reverse_between(2, 4)
my_linked_list.print_list()

# 1 -> 2 -> 3 -> 4 -> 5,  reverse indexes 0 to 2   (the head changes)
my_linked_list = LinkedList(1)
for value in [2, 3, 4, 5]:
    my_linked_list.append(value)

my_linked_list.reverse_between(0, 2)
my_linked_list.print_list()



"""
    EXPECTED OUTPUT:
    ----------------
    1 -> 2 -> 5 -> 4 -> 3
    3 -> 2 -> 1 -> 4 -> 5

"""

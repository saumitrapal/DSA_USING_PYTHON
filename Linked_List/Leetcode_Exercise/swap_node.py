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

    def swap_pairs(self):
        dummy_node = Node(0)
        dummy_node.next = self.head
        
        previous = dummy_node
        first = self.head
        
        while first and first.next:
            second = first.next
            
            previous.next = second
            first.next = second.next
            second.next = first
            
            previous = first    
            first = first.next
        
        self.head = dummy_node.next
        
        
               
        



# 1 -> 2 -> 3 -> 4   (even number of nodes)
my_linked_list = LinkedList(1)
for value in [2, 3, 4]:
    my_linked_list.append(value)

my_linked_list.swap_pairs()
my_linked_list.print_list()


# 1 -> 2 -> 3 -> 4 -> 5   (odd: 5 has no partner)
my_linked_list = LinkedList(1)
for value in [2, 3, 4, 5]:
    my_linked_list.append(value)

my_linked_list.swap_pairs()
my_linked_list.print_list()



"""
    EXPECTED OUTPUT:
    ----------------
    2 -> 1 -> 4 -> 3
    2 -> 1 -> 4 -> 3 -> 5

"""

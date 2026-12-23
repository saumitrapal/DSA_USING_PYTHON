class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.length = 1

    def merge_k(self, other_lists):
        """Merge every list in other_lists into this list, in sorted order."""
        pass
        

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

list_1 = LinkedList(1)
list_1.append(4)
list_1.append(5)
list_2 = LinkedList(1)
list_2.append(3)
list_2.append(4)
list_3 = LinkedList(2)
list_3.append(6)
list_1.merge_k([list_2, list_3])
list_1.print_list()
print("Length:", list_1.length)

list_4 = LinkedList(5)
list_4.append(9)
list_4.merge_k([LinkedList(7), LinkedList(2)])
list_4.print_list()
print("Length:", list_4.length)



"""
    EXPECTED OUTPUT:
    ----------------
    1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
    Length: 8
    2 -> 5 -> 7 -> 9
    Length: 4

"""

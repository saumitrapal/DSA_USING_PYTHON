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

    def reorder_list(self):
        if self.head is None or self.head.next is None:
            return
        # Find the middle: fast moves twice as fast as slow.
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        # Split, so the first half ends at slow.
        second = slow.next
        slow.next = None
        # Reverse the second half, so it can be walked from the back.
        prev = None
        current = second
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        # Weave: one node from each half at a time.
        first = self.head
        second = prev
        while second is not None:
            # Save both before any link changes.
            first_next = first.next
            second_next = second.next
            first.next = second
            second.next = first_next
            first = first_next
            second = second_next

my_list = LinkedList(1)
my_list.append(2)
my_list.append(3)
my_list.append(4)
my_list.append(5)
print("Before:", end=" ")
my_list.print_list()
my_list.reorder_list()
print("After: ", end=" ")
my_list.print_list()

even_list = LinkedList(1)
even_list.append(2)
even_list.append(3)
even_list.append(4)
print("Before:", end=" ")
even_list.print_list()
even_list.reorder_list()
print("After: ", end=" ")
even_list.print_list()

"""
    EXPECTED OUTPUT:
    ----------------
    Before: 1 -> 2 -> 3 -> 4 -> 5
    After:  1 -> 5 -> 2 -> 4 -> 3
    Before: 1 -> 2 -> 3 -> 4
    After:  1 -> 4 -> 2 -> 3

"""

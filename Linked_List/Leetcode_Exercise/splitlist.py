class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value=None):
        if value is None:
            self.head = None
            self.length = 0
        else:
            self.head = Node(value)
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

    def splitlist(self):
        second_list = LinkedList()

        # Use 'or' to avoid AttributeError when self.head is None
        if not self.head or not self.head.next:
            return self, second_list

        slow = self.head
        fast = self.head.next
        first_half_length = 1

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            first_half_length += 1

        # Wrap the second half in a new LinkedList and sync lengths
        second_list.head = slow.next
        second_list.length = self.length - first_half_length

        slow.next = None
        self.length = first_half_length

        return self, second_list


my_linked_list = LinkedList(1)
for value in [2, 3, 4]:
    my_linked_list.append(value)

print("Original:")
my_linked_list.print_list()  # 1 -> 2 -> 3 -> 4

first_half, second_half = my_linked_list.splitlist()

print("First half:")
first_half.print_list()      # 1 -> 2
print("Second half:")
second_half.print_list()     # 3 -> 4
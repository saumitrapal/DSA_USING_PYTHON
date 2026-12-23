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

    def add_two_numbers(self, other):
        result = None
        last = None
        a = self.head
        b = other.head
        carry = 0
        
        while a is not None or b is not None or carry > 0:
            total = carry
            if a is not None:
                total += a.value
                a = a.next
            if b is not None:
                total += b.value
                b = b.next
            digit = total % 10
            carry = total // 10
            
            if result is None:
                result = LinkedList(digit)
                last = result.head
            else:
                last.next = Node(digit)
                last = last.next
                result.length += 1
        return result



# 342 + 465 = 807, stored with the ones digit first
list1 = LinkedList(2)
list1.append(4)
list1.append(3)
list2 = LinkedList(5)
list2.append(6)
list2.append(4)
list1.add_two_numbers(list2).print_list()

# 99 + 1 = 100: the last carry makes a new digit
list3 = LinkedList(9)
list3.append(9)
list4 = LinkedList(1)
list3.add_two_numbers(list4).print_list()



"""
    EXPECTED OUTPUT:
    ----------------
    7 -> 0 -> 8
    0 -> 0 -> 1

"""

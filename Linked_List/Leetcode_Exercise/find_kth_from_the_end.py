class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        
class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
        
    def append(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return True
    
def find_kth_from_end(ll, k):
    fast = ll.head
    slow = ll.head
    for _ in range(k):
        if fast is None:
            return None
        fast = fast.next
    
    while fast:
        fast = fast.next
        slow = slow.next
        
    return slow
        
        
        
my_linked_list = LinkedList(1)
my_linked_list.append(2)
my_linked_list.append(3)
my_linked_list.append(4)
my_linked_list.append(5)

print( find_kth_from_end(my_linked_list, 2).value )   # 2nd from the end
print( find_kth_from_end(my_linked_list, 5).value )   # k equals the length
print( find_kth_from_end(my_linked_list, 6) )         # k is too big

          
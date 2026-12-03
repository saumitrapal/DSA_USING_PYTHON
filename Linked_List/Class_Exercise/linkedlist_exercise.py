class Node():   #class
    def __init__(self, value):  #constructor
        self.value = value  #attribute
        self.next = None    #attribute
        
class LinkedList():     #class
    def __init__(self, value):  #constructor
        new_node = Node(value)
        self.head = new_node    #attribute 
        self.tail = new_node    #attribute
        self.length = 1         #attribute
        
    def print_list(self):   #method
        temp = self.head    #attribute
        while temp is not None:
            print(temp.value)
            temp = temp.next
    
    def empty(self):
        self.head = None
        self.tail = None
        self.length = 0   
    
    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return next
    
    def pop(self):
        if self.length == 0:
            return None
        temp = self.head
        pre = self.head
        
        while temp.next:
            pre = temp
            temp = temp.next
        self.tail = pre
        self.tail.next = None
        self.length -= 1
        
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp
    
    def prepend(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True
    
    def pop_first(self):
        if self.length == 0:
            return None
        
        temp = self.head
        self.head = self.head.next
        temp.next = None
        self.length -= 1
        
        if self.length == 0:
            self.tail = None
        return temp
    
    def get(self, index):
        if index < 0 or index >= self.length:
            return None
        temp = self.head
        
        for _ in range(index):
            temp = temp.next
        return temp
    
    def set_value(self, index, value):
        if index < 0 or index >= self.length or self.length == 0:
            return False
        temp = self.head
        
        for _ in range(index):
            temp = temp.next
            
        temp.value = value
        return True
        
    def insert(self, index, value):
        if index < 0 or index > self.length:
            return False
        if index == 0:
            return self.prepend(value)
        if index == self.length:
            return self.append(value)
        
        new_node = Node(value)
        temp = self.get(index - 1)
        new_node.next = temp.next
        temp.next = new_node
        self.length += 1
        return True
    
    def remove(self, index):
        if index < 0 or index >= self.length:
            return None
        if index == 0:
            return self.pop_first()
        if index == self.length - 1:
            return self.pop()
        
        prev = self.get(index - 1)
        temp = prev.next
        prev.next = temp.next
        temp.next = None
        self.length -= 1
        return temp
        
    def reverse(self):
        temp = self.head
        self.head = self.tail
        self.tail = temp
        after = temp.next
        before = None
        
        for _ in range(self.length):
            after = temp.next
            temp.next = before
            before = temp
            temp = after
            
            
        
my_linked_list = LinkedList(4)  #instance or object of LinkedList class
# my_linked_list.empty()
my_linked_list.append(5)
my_linked_list.append(6)
my_linked_list.pop()
my_linked_list.prepend(10)
my_linked_list.pop_first()
my_linked_list.remove(0)
my_linked_list.reverse()
print(my_linked_list.insert(5, 10000))
# print(my_linked_list.set_value(1, 100))

print(my_linked_list.print_list())
print(my_linked_list.get(10))



# print('Head:', my_linked_list.head.value)
# print('Tail:', my_linked_list.tail.value)
# print('Length:', my_linked_list.length)
# print('Head and tail are the same node:', my_linked_list.head is my_linked_list.tail)
        


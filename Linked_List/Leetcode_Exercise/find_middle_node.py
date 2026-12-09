# ==============================================================================
# LL: Find Middle Node (LeetCode 876)
# ==============================================================================
# Implement the `find_middle_node` method for the `LinkedList` class.
# It returns the middle node of the list.
#
# This is LeetCode 876 (Middle of the Linked List), a common interview question.
# Your version has two twists:
#   1. This LinkedList has no `length` attribute. You can't count your way to
#      the middle, so use only `head` and the `next` pointers.
#   2. The list can be empty. LeetCode never tests that case.
#
# ------------------------------------------------------------------------------
# What to Return
# ------------------------------------------------------------------------------
# - The middle node itself, not its value
# - Odd number of nodes: the exact middle node
# - Even number of nodes: the first node of the second half
# - Empty list: None
#
# ------------------------------------------------------------------------------
# Examples
# ------------------------------------------------------------------------------
# Example 1:
#   Input:  1 -> 2 -> 3 -> 4 -> 5
#   Output: node 3
#   Explanation: 5 nodes, so there is one exact middle.
#
# Example 2:
#   Input:  1 -> 2 -> 3 -> 4
#   Output: node 3
#   Explanation: 4 nodes, so there are two middles (2 and 3). Return the second.
#
# Example 3:
#   Input:  1 -> 2
#   Output: node 2
#   Explanation: Two middles (1 and 2). Return the second one.
#
# Example 4:
#   Input:  an empty list
#   Output: None
#   Explanation: An empty list has no middle node.
#
# ------------------------------------------------------------------------------
# Rules
# ------------------------------------------------------------------------------
# - Use two pointers, `slow` and `fast`, both starting at `head`. `slow` moves
#   one node at a time and `fast` moves two.
# - Go through the list only once, in a single loop.
# - O(n) time and O(1) extra space. Don't copy the nodes into a Python list.
# - Don't change the list. Leave `self.head` and `self.tail` where they are.
#
# ------------------------------------------------------------------------------
# What the Tests Check
# ------------------------------------------------------------------------------
# - Lists with 1 to 6 nodes, 100 and 101 nodes, and an empty list.
# - Lists whose values aren't in order, and lists where every value is the
#   same, ensuring the answer comes from node position rather than value.
# - Verifies that the actual node from the list is returned and the list
#   remains unchanged.
# ==============================================================================

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        
class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        
    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next
            
    def append(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return True
        
    def find_middle_node(self):
        fast = self.head
        slow = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow
        
            
            
            
# my_linkedlist = Linkedlist(4)
# my_linkedlist.append(5)
# my_linkedlist.print_list()

odd_list = LinkedList(1)
odd_list.append(2)
odd_list.append(3)
odd_list.append(4)
odd_list.append(5)

even_list = LinkedList(1)
even_list.append(2)
even_list.append(3)
even_list.append(4)
even_list.append(5)
even_list.append(6)

print( even_list.find_middle_node().value )

print( odd_list.find_middle_node().value )

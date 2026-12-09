# ==============================================================================
# LL: Has Loop (LeetCode 141)
# ==============================================================================
# Implement the `has_loop` method for the `LinkedList` class.
# It returns `True` if the list has a loop and `False` if it doesn't.
#
# This is LeetCode 141 (Linked List Cycle), a common interview question.
# The only difference is that yours is a method on the `LinkedList` class
# instead of a function that takes `head`.
#
# ------------------------------------------------------------------------------
# What to Return
# ------------------------------------------------------------------------------
# - `True` if the list has a loop
# - `False` if it doesn't
# - Empty list: `False`
#
# ------------------------------------------------------------------------------
# Examples
# ------------------------------------------------------------------------------
# Example 1:
#   Input:  1 -> 2 -> 3 -> 4, and 4 points back to 2
#   Output: True
#   Explanation: Following `next` from 4 goes back to 2, so you never reach None.
#
# Example 2:
#   Input:  1 -> 2 -> 3 -> 4 -> None
#   Output: False
#   Explanation: The list ends at None, so there's no loop.
#
# Example 3:
#   Input:  1, and 1 points to itself
#   Output: True
#   Explanation: One node can still be a loop.
#
# Example 4:
#   Input:  an empty list
#   Output: False
#   Explanation: No nodes, so no loop.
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
        self.length = 1
        
    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True
    
    def has_loop(self):
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True    
        return False
            
    
# A loop: 1 -> 2 -> 3 -> 4, and 4 points back to 2
loop_list = LinkedList(1)
loop_list.append(2)
loop_list.append(3)
loop_list.append(4)
loop_list.tail.next = loop_list.head.next

print(loop_list.has_loop())


# No loop: 1 -> 2 -> 3 -> 4 -> None
no_loop_list = LinkedList(1)
no_loop_list.append(2)
no_loop_list.append(3)
no_loop_list.append(4)

print(no_loop_list.has_loop())

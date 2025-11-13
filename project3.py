# Jill Campbell
# Cyber Programming Project 3

# This program will simulate a system that keeps track of online client orders to your small business. 

from collections import deque # used for the queue

# Node for linked list
class Node: 
    def __init__(self, data):
        self.data = data
        self.next = None 

# Stores all orders created (linked list)
class LinkedList:
    def __init__(self):
        self.head = None

    # add new node at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
    # print all orders in list
    def display(self):
        if self.head is None:
            print("No past orders.")
            return
        current = self.head
        while current is not None:
            order = current.data
            print("Order #", order["order_number"], "-", order["customer_name"], "-", order["product_name"])
            current = current.next

    # Counts how many orders are in list
    def recursive_count(self, node=None):
        if node is None:
            node = self.head

        if node is None:
            return 0
        
        return 1 + self.recursive_count(node.next)

# Queue for orders
order_queue = deque()

# Stack for completed orders
completed_stack = []

# Shows all orders ever (linked list)
order_history = LinkedList()

# Adds unique number to each order
next_order_number = 1

# Add a new order to the queue
def new_order():
    global next_order_number 

    customer = input("Customer name: ")
    product = input("Product name: ")

    order = {
        "order_number": next_order_number,
        "customer_name": customer, 
        "product_name": product
    }

    order_queue.append(order) # queue
    order_history.insert_end(order) # history

    print("Order added.")

    next_order_number += 1

def complete_next_order():
    if not order_queue:
        print("No orders to complete.")
        return
    
    order = order_queue.popleft() # take first order
    completed_stack.append(order) # add to stack

    print("Order completed.")

# Undoes the last completed order
def undo_last_order():
    # If there are no completed orders then there is nothing to undo
    if not completed_stack:
        print("No orders to undo.")
        return
    
    # Take the most recent completed order from the stack
    order = completed_stack.pop()

    # Put it back at the front of the queue
    order_queue.appendleft(order)

    print("Last order moved back to the queue.")

# Shows current orders in queue
def display_queue():
    if not order_queue:
        print("No current orders.")
        return
    
    print("Current orders in queue:")
    # look through queue
    for order in order_queue:
        print("Order #", order["order_number"], "-", order["customer_name"], "-", order["product_name"])

# Shows all orders created
def display_all_orders():
    print("All past orders: ")
    order_history.display()

# Counts all orders
def count_total_orders():
    total = order_history.recursive_count()
    print("Total orders ever:", total)

# Menu to show choices for user

def print_menu():
    print("\n1. Add a new order.")
    print("2. Complete the next order.")
    print("3. Undo the last order.")
    print("4. Display current orders.")
    print("5. Display all past orders.")
    print("6. Count total orders ever.")
    print("7. Exit")

# Main loop that keeps program running

def main():
    while True:
        print_menu()
        choice = input("Choose: ")

        if choice == "1":
            new_order()
        elif choice == "2":
            complete_next_order()
        elif choice == "3":
            undo_last_order()
        elif choice == "4":
            display_queue()
        elif choice == "5":
            display_all_orders()
        elif choice == "6":
            count_total_orders()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")

main()
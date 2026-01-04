class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insert_begin(head, data):
    new_node = Node(data)
    new_node.next = head
    return new_node

def print_list(head):
    while head:
        print(head.data, end=" -> ")
        head = head.next

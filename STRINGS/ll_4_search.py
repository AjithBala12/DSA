def search(head, key):
    while head:
        if head.data == key:
            return True
        head = head.next
    return False

class LinkedList:
    def __init__(self):
        self.list = []

l = LinkedList()
l.list.append(1)
l.list.append(2)
l.list.append(3)
l.list.append(4)
l.list.append(5)

print("The linked list is: ")
for items in l.list:
    print(items,end=" -> "if items != l.list[-1] else "")

l2 = LinkedList()
while l.list:
    l2.list.append(l.list.pop())

print("\n The reversed linked list is: ")
for items in l2.list:
    print(items,end=" -> "if items != l2.list[-1] else "")
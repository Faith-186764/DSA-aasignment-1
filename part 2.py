class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
first_node= Node(10)
second_node= Node(20)
third_node= Node(30)

first_node.next= second_node
second_node.next = third_node

current= first_node
while current is not None:
    print(current.data)
    current= current.next
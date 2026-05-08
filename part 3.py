class Node:
    def __init__(self, data):
        self.data= data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node= Node(data)

        if self.head is None:
            self.head = new_node
            return
        last= self.head
        while last.next is not None:
            last = last.next
        last.next= new_node

    def display(self):
        if self.head is None:
            print("Empty list") 
            return
        
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current= current.next
        print("None")
    
    def search(self, data):
        current = self.head
        while current is not None:
            if current.data ==data:
                return True
            current = current.next
        return False
        
if __name__ == "__main__":
    my_list= LinkedList()

    my_list.append(5)
    my_list.append(10)
    my_list.append(15)

    my_list.display()

    print(my_list.search(10))
    print(my_list.search(99))
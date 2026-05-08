Admisiion number 186764
1. a class acts as a blueprint that defines the structure of nodes and the operations(methods) that can be performed on the linkedlist, allowing you to create multiple organized, reusable list instances

2.A node is a single container that holds one piece of data and a reference to the next node while A linkedlist is the entire collection that keeps track of the head node and provides methods to manage all nodes together

3.None is used to mark the end of the linkedlist. The last node in the list has its next attribute set to None, indicating there are no more nodes after it. This essential because when traversing the list, your loop knows when to stop.

4.A linkedlist stores nodes in scattered memory locations with each node pointing to the next, making insertions and deletions faster at the beginning, while a python list stores elements in a single continuous block of memory, allowing direct fast access by index but requiring shifting of elements when inserting or deleting at the beginning

5.OOP is useful because it bundles data and the operations that work on that data into a single class, providing encapsulation(hiding internal details), reusability(creating multiple instances), and organized, maintainable code that is intuitive to use

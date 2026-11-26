class Node:
    def __init__(self: Node, data: int) -> None:
        self.prev: Node|None=None
        self.data: int=data
        self.next: Node|None=None


class DoublyLinkedList:
    def __init__(self: DoublyLinkedList) -> None:
        self.head: Node|None=None


    def is_empty(self: DoublyLinkedList)->bool:
        if self.head is None:
            return True
        return False

    def insert_begin(self: DoublyLinkedList, data: int)->None:
        newNode: Node=Node(data)
        if self.is_empty():
            self.head=newNode
            return
        else:
            newNode.next=self.head
            assert self.head is not None
            self.head.prev=newNode
            self.head=newNode

    def insert_end(self: DoublyLinkedList, data: int)->None:
        newNode: Node=Node(data)
        if self.is_empty():
            self.head= newNode
            return
        else:
            temp: Node|None=self.head
            assert temp is not None
            while temp.next is not None:
                temp=temp.next
            newNode.prev=temp
            temp.next=newNode

    def display(self: DoublyLinkedList)->None:
        if self.is_empty():
            print("List is Empty")
            return
        else:
            temp: Node|None=self.head
            assert temp is not None
            while temp is not None:
                print(f'{temp.data}-> ',end="")
                temp=temp.next
            print("end")

    def display_rev(self: DoublyLinkedList)->None:
        if self.is_empty():
            print("List is Empty")
            return
        else:
            temp: Node|None=self.head
            assert temp is not None
            while temp.next is not None:
                temp=temp.next
            while temp is not None:
                print(f'{temp.data}-> ',end="")
                temp=temp.prev
            print("head")

# execution
l1 = DoublyLinkedList()
l1.insert_end(30)
l1.insert_end(40)
l1.insert_end(50)
l1.display()
l1.insert_begin(10)
l1.insert_begin(20)
l1.display()
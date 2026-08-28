#  Single LinkList - Insert,Add,Count,Max :
class Node():
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList():
    def __init__(self):
        self.head=None
    
    def insert(self,data):
        new_node=Node(data)
        
        if self.head ==None:
            self.head=new_node
        else:
            current=self.head
            while current.next:
                current=current.next
            current.next=new_node
    
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def add(self):
        sum=0
        current = self.head
        while current:
            sum+=current.data
            current = current.next
        print(sum)

    def countnode(self):
        count=0
        current = self.head
        while current:
            count+=1
            current = current.next
        print(count)
    def max(self):
        max=0
        current = self.head
        while current:
            if current.data>max:
               max=current.data
               current = current.next
            else:
                current = current.next
        print(max)
    # def insertp(self,pos,data):
    #     new_node=Node(data)
    #     current=self.head
    #     if(pos==0):
    #         current=new_node
    #         print(current.data,end="->")
    #         current.next=self.head
    #         link.display()

       
            


link = LinkedList()
link.insert(10)
link.insert(20)
link.insert(30)
link.display()
link.add()
link.countnode()
link.max()
link.insertp(0,15)
link.display()

#Circular Linked List:


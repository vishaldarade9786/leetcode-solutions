class integers:
    def __init__(self,value=0,next=None):
        self.value=value
        self.next=next
    
a=integers(1)
b=integers(2)
c=integers(3)
d=integers(4)

a.next=b
b.next=c
c.next=d

head=a
current=head
while current!=None:
    print(current.value)
    current=current.next
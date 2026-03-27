class priorityQueueEntry:
    def __init__(self,value,p):
        self.value=value
        self.p=p
class PriorityQueue:
    def __init__(self):
        self.qlist=[]
    def IsEmpty(self):
        return len(self.qlist)==0

    def Queue_Length(self):
        return len(self.qlist)
    def Enqueue(self,value,priority):
        data_item=priorityQueueEntry(value,priority)
        self.qlist.append(data_item)
    def Dequeue(self):
        if self.IsEmpty():
            print("Cannot perform Dequeue operation")
            return
        else:
            highest_priority=self.qlist[0].p
            index=0
            for i in range(0,self.Queue_Length()):
                if highest_priority>self.qlist[i].p:
                    highest_priority=self.qlist[i].p
                    index=i
            del_item=self.qlist.pop(index)
            print("thw deleted item is",del_item.value)
    def display(self):
        if self.IsEmpty():
            print("Queue is empty")
        else:
            for x in range(0,self.Queue_Length()):
                print(self.qlist[x].value,":",self.qlist[x].p)
pq=PriorityQueue()
while(True):
    print("1:Enqueue 2:Dequeue 3:Display 4:Length 5:Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        value=input("enter the item to insert")
        priority=int(input("enter your priority:"))
        pq.Enqueue(value,priority)
    elif choice==2:
        pq.Dequeue()
    elif choice==3:
        pq.display()
    elif choice==4:
        print("length of queue is:",pq.Queue_Length())
    else:
        break
            
                   
        

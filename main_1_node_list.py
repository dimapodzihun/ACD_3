class Node:
  def __init__(self,data):
    self.data=data
    self.next=None

class List:
  def __init__(self):
    self.head=None

  #Додвання елементу в кінець списку
  def append(self,data):
    new_node=Node(data)

    if self.head is None:
      self.head=new_node
      return

    current=self.head
    while current.next:
      current=current.next
    current.next=new_node

  #Кількість елементів в списку
  def lenght(self):
    current=self.head
    cnt=0
    while current:
      current=current.next
      cnt+=1
    return cnt

  #Виведення списку
  def print_to_list(self):
    current=self.head
    txt=""
    if self.head is None:
      return ""
    else:
      while current:
        txt+=str(current.data)+" "
        current=current.next
      return txt

  #додавання елементу в довільне місце
  def insert(self,index,data):
    new_node=Node(data)
    current=self.head
    #додавання елемента на перше місце:
    if index==0:
      current=self.head
      new_node.next=current
      self.head=new_node
      return
    #додавання елемента між першим та останнім місцем:
    elif (index>0) and (index<self.lenght()):
      cnt_in=1
      while current.next:
        if index==cnt_in:
          new_node.next=current.next
          current.next=new_node
          return
        current=current.next
        cnt_in+=1
    #додовання елемента на останнє місце:
    elif index>=self.lenght():
      self.append(data)
      return

  #видалення елемента через індекс:
  def pop(self,index):
    current=self.head
    if self.head is None:
      return
    #видалення елемента на початку
    if index==0:
      current=current.next
      self.head=current
      return

    #видалення елемента між першим та останнім місцем
    elif (index>0) and (index<self.lenght()):
      cnt_aa=1
      while current.next:
        if index==cnt_aa:
          current.next=current.next.next
          return
        current=current.next
        cnt_aa+=1

    #видалення елемента в кінці списку
    elif index>=self.lenght():
      while current.next:
        if current.next.next==None:
          current.next=None
          return
        current=current.next

  #видалення елемента за значенням:
  def remove(self,data):
    current=self.head
    if self.head is None:
        return
    #видалення елемента, якщо він на початку списку
    if current.data==data:
        self.head=self.head.next
        return
    while current.next:
      #видалення елемента, якщо він не на початку списку
      if current.next.data==data:
        current.next=current.next.next
        return
      current=current.next
  #пошук за заданим ключем
  def find(self,data):
    cnt_i=0
    current=self.head
    while current:
      if current.data==data:
        return "Found! "+f"index: {cnt_i}"
      current=current.next
      cnt_i+=1
    return "Not found!"
ll=List()
#додавання елемента в список
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
#виведення списку
print("Print Array:",ll.print_to_list())
#виведення кількості елементів в списку
print("len array:",ll.lenght())
print("-----------")
#додвання елемента на початок списку
ll.insert(0,44)
print("Print Array:",ll.print_to_list())
print("len array:",ll.lenght())
#додавання елемента між першим та останнім місцем
ll.insert(3,66)
print("Print Array:",ll.print_to_list())
print("len array:",ll.lenght())
#додавання елемента на останнє місце
ll.insert(10,88)
print("Print Array:",ll.print_to_list())
print("len array:",ll.lenght())
print("-----------")
#видалення елемента на початку за індексом
ll.pop(0)
print("Print Array:",ll.print_to_list())
print("len array:",ll.lenght())
#видалення елемента за індексом між першим та останнім елементами
ll.pop(3)
print("Print Array:",ll.print_to_list())
print("len array:",ll.lenght())
#видалення елемента за індексом останній елемент
ll.pop(5)
print("Print Array:",ll.print_to_list())
print("len array:",ll.lenght())
print("-----------")
#видалення елемента за значенням
ll.remove(10)
print("Print Array:",ll.print_to_list())
print("len array:",ll.lenght())
#знаходження елемента за ключем
print(ll.find(20))
print(ll.find(99))
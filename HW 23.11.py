# task 1

class Node:
    def __init__(self,data,next):
        self.data = data
        self.next = next

first = Node("Київ",None)
second = Node("Львів", None)
third = Node("Одеса", None)
fourth = Node("Харків", None)

first.next = second
second.next = third
third.next = fourth
fourth.next = None

print(first.data)
print(first.next.data)
print(first.next.next.data)
print(first.next.next.next.data)

# task 2

count = 0

class Node:
    def __init__(self,data,next):
        self.data = data
        self.next = next

f1 = Node(10,None)
f2 = Node(25,None)
f3 = Node(40,None)
f4 = Node(55,None)
f5 = Node(70, None)

f1.next = f2
f2.next = f3
f3.next = f4
f4.next = f5

current = f1

while current != None:
    print(current.data)
    current = current.next
    count += 1

print("Кількість вузлів у списку:",count)

# task 3

правильный порядок: Interstellar -> Dune -> Avatar -> Titanic

class Node:
    def __init__(self,data,next):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def add_first(self,new_film):
        new_node = Node(new_film,None)
        new_node.next = self.head
        self.head = new_node

    def display(self):
        current = self.head
        while current != None:
            print(current.data)
            current = current.next

film1 = LinkedList()
film1.add_first("Titanic")
film1.add_first("Avatar")
film1.add_first("Dune")
film1.add_first("Interstellar")
film1.display()

# task 4

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_last(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def contains(self, value):
        current = self.head

        while current is not None:
            if current.data == value:
                return True

            current = current.next

        return False


students = LinkedList()

students.add_last("Анна")
students.add_last("Максим")
students.add_last("Ирина")
students.add_last("Олексій")
students.add_last("Марія")

search_name = input("Введите имя студента для поиска: ")

if students.contains(search_name):
    print(f"Студент {search_name} найден!")
else:
    print(f"Студент {search_name} не найден!")
# task 5

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_first(self, song):
        new_node = Node(song)
        new_node.next = self.head
        self.head = new_node

    def add_last(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def show(self):
        current = self.head

        if current is None:
            print("Плейлист пуст!")
            return

        while current is not None:
            print(current.data)
            current = current.next

    def count(self):
        current = self.head
        counter = 0

        while current is not None:
            counter += 1
            current = current.next

        return counter

    def contains(self, song):
        current = self.head

        while current is not None:
            if current.data == song:
                return True

            current = current.next

        return False


playlist = LinkedList()

for i in range(5):
    song = input(f"Введите название песни №{i + 1}: ")
    playlist.add_last(song)

print("\nВаш плейлист:")
playlist.show()

print("\nКоличество песен:", playlist.count())

first_song = input("\nВведите песню для добавления в начало: ")
playlist.add_first(first_song)

last_song = input("Введите песню для добавления в конец: ")
playlist.add_last(last_song)

print("\nОбновленный плейлист:")
playlist.show()

print("\nКоличество песен:", playlist.count())

search_song = input("\nВведите песню для поиска: ")

if playlist.contains(search_song):
    print("Песня найдена!")
else:
    print("Песня не найдена!")

# task 6

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Train:
    def __init__(self):
        self.head = None

    def add_wagon(self, number):
        new_wagon = Node(number)

        if self.head is None:
            self.head = new_wagon
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_wagon

    def show_train(self):
        current = self.head

        while current is not None:
            print(f"[{current.data}]", end=" → ")
            current = current.next

        print("None")

    def count_wagons(self):
        current = self.head
        counter = 0

        while current is not None:
            counter += 1
            current = current.next

        return counter

    def find_wagon(self, number):
        current = self.head

        while current is not None:
            if current.data == number:
                return True

            current = current.next

        return False


train = Train()

train.add_wagon(1)
train.add_wagon(2)
train.add_wagon(3)
train.add_wagon(4)
train.add_wagon(5)

print("Наш поезд:")
train.show_train()

print("Количество вагонов:", train.count_wagons())

search_number = int(input("Введите номер вагона для поиска: "))

if train.find_wagon(search_number):
    print(f"Вагон №{search_number} найден!")
else:
    print(f"Вагон №{search_number} не найден!")

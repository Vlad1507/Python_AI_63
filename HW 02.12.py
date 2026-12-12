import time
import threading
from os import name
from threading import Thread
import random



# task 1  (добавление "UP", "DOWN" сделано для себя для нагллядности работы при смешивании)

def count_up():
    for i in range(1,11):
        print("UP",i)
        time.sleep(0.5)

def count_down():
    for i in range(10,0,-1):
        print("DOWN",i)
        time.sleep(0.5)

thread_1 = Thread(target = count_up)
thread_2 = Thread(target = count_down)

thread_1.start()
thread_2.start()

thread_1.join()
thread_2.join()

# task 2

def download_file(file_name,download_time):
    print("Початок завантаження", file_name)
    time.sleep(download_time)
    print(file_name, "завантажено")

thread_1 = Thread(target=download_file, args=("photo.jpg",2))
thread_2 = Thread(target=download_file, args=("video.mp4", 4))
thread_3 = Thread(target=download_file, args=("document.pdf", 3))

thread_1.start()
thread_2.start()
thread_3.start()

thread_1.join()
thread_2.join()
thread_3.join()

print("Усі файли завантажено")

# task 3

def runner(name):
    for i in range(1,6):
        print("Спортсмен",name,"пройшов етап",i)
        time.sleep(random.uniform(0.5,1.5))
    print("Спортсмен",name,"фінішував")

thread_1 = Thread(target=runner, args=("Олег",))
thread_2 = Thread(target=runner, args=("Анна",))
thread_3 = Thread(target=runner, args=("Максим",))

thread_1.start()
thread_2.start()
thread_3.start()

thread_1.join()
thread_2.join()
thread_3.join()

# task 4

def calculate_sum(start,end):
    total = 0
    for i in range(start, end+1):
        total += i
    print("Сума чисел від",start,"до",end,":",total)

first_range_start = int(input("Введіть початок першого діапазону:"))
first_range_end = int(input("Введіть кінець першого діапазону:"))
second_range_start = int(input("Введіть початок другого діапазону:"))
second_range_end = int(input("Введіть кінець другого діапазону:"))

thread_1 = Thread(target=calculate_sum, args=(first_range_start,first_range_end))
thread_2 = Thread(target=calculate_sum, args=(second_range_start,second_range_end))

thread_1.start()
thread_2.start()

thread_1.join()
thread_2.join()

print("Обчислення завершено")

# task 5

threads = []

orders = [
    ("Pizza", 4),
    ("Coffee", 2),
    ("Burger", 3),
    ("Pasta", 5)
]

def prepare_order(dish_name,cooking_time):
    print("Починаємо готувати",dish_name)
    time.sleep(cooking_time)
    print(dish_name,"готово!")

for order in orders:
    dish_name, cooking_time = order
    threads.append(Thread(target=prepare_order, args=(dish_name,cooking_time)))

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print("Усі замовлення готові")

# task 6

def deliver_order(courier):
    print(courier,"отримав замовлення")
    time.sleep(random.uniform(1, 5))
    print(courier,"забрав замовлення")
    time.sleep(random.uniform(1, 5))
    print(courier,"їде до клієнта")
    time.sleep(random.uniform(1, 5))
    print(courier,"замовлення доставлено")

courier_1 = Thread(target=deliver_order, args=("Іван",))
courier_2 = Thread(target=deliver_order, args=("Сергій",))
courier_3 = Thread(target=deliver_order, args=("Микола",))

start_time = time.time()

courier_1.start()
courier_2.start()
courier_3.start()

courier_1.join()
courier_2.join()
courier_3.join()

end_time = time.time()
print("Час виконання з потоками:", end_time - start_time, "секунд")

print("=== УСІ ЗАМОВЛЕННЯ ДОСТАВЛЕНО ===")

start_time = time.time()

deliver_order("Іван")
deliver_order("Сергій")
deliver_order("Микола")

end_time = time.time()
print("Час виконання без потоків:", end_time - start_time, "секунд")








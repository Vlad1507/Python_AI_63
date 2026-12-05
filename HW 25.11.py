# task 1

stack = []

stack.append("Box 1")
stack.append("Box 2")
stack.append("Box 3")
stack.append("Box 4")
stack.append("Box 5")

print("Розвантажено:", stack.pop())
print("Розвантажено:", stack.pop())
print("Розвантажено:", stack.pop())
print("Розвантажено:", stack.pop())
print("Розвантажено:", stack.pop())

print("Вантажівка порожня.")

# Box 5 буде розвантажено першим, тому що у стеку діє принцип LIFO. Тому який останній елемент
# додано, то його першим і буде видалено

# task 2

stack = []

text = input("Enter text: ")

for i in text:
    stack.append(i)

result = ""

while stack:
    result += stack.pop()

print(result)

if result.lower() == text.lower():
    print("Слово являється паліндромом")
else:
    print("Слово не являється паліндромом")

# task 3

from collections import deque
import datetime

requests_queue = deque()
statistics_queue = deque()

while True:
    user = input("Enter user name:")
    if user == "stop":
        break
    else:
        request = input("Enter user request:")
        priority = int(input("Enter user priority:"))

    new_request = {
    "user": user,
    "request": request,
    "priority": priority
    }

    requests_queue.append(new_request)

    current_time = datetime.datetime.now()

    new_statistics = {
        "user": user,
        "time": current_time
    }

    statistics_queue.append(new_statistics)

while requests_queue:
    current_request = requests_queue[0]
    for item in requests_queue:
        if item["priority"] < current_request["priority"]:
            current_request = item
    requests_queue.remove(current_request)
    print(current_request["user"])
    print(current_request["request"])
    print(current_request["priority"])

for i in statistics_queue:
    print("Name user:", i["user"])
    print("Time request:", i["time"])





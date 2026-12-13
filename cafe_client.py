
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

print("Підключено до кав'ярні!")
print("Доступні команди: MENU, ORDER, BILL, EXIT")

while True:
    message = input("Введіть команду: ")

    client.sendall(message.encode("UTF-8"))

    response = client.recv(1024).decode("UTF-8")

    print("Server response:")
    print(response)

    if message.strip().upper() == "EXIT":
        break

client.close()

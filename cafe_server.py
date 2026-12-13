
import socket
import threading

menu = {
    "еспресо": 45,
    "капучино": 65,
    "лате": 70,
    "круасан": 55
}


def handle_client(connection, addr):
    print("Client connection:", addr)

    order = {}

    while True:
        data = connection.recv(1024)

        if not data:
            break

        message = data.decode("UTF-8").strip()
        parts = message.split()

        command = parts[0].upper() if parts else ""

        if command == "MENU":
            response = "Меню:\n"
            for name, price in menu.items():
                response += f"{name} - {price} грн\n"

        elif command == "ORDER":
            if len(parts) != 3:
                response = "Формат: ORDER <позиція> <кількість>"
            else:
                item = parts[1].lower()

                try:
                    quantity = int(parts[2])

                    if quantity <= 0:
                        response = "Кількість має бути додатним цілим числом"
                    elif item not in menu:
                        response = f"Позиції '{item}' немає в меню"
                    else:
                        order[item] = order.get(item, 0) + quantity
                        response = f"Додано: {item} x {quantity}"

                except ValueError:
                    response = "Кількість має бути додатним цілим числом"

        elif command == "BILL":
            if not order:
                response = "Замовлення порожнє"
            else:
                total = 0
                response = "Ваше замовлення:\n"

                for item, quantity in order.items():
                    price = menu[item] * quantity
                    total += price
                    response += f"{item} x {quantity} = {price} грн\n"

                response += f"Разом: {total} грн"

        elif command == "EXIT":
            response = "Дякуємо! До побачення"
            connection.sendall(response.encode("UTF-8"))
            break

        else:
            response = f"Невідома команда: {command}"

        connection.sendall(response.encode("UTF-8"))

    connection.close()
    print("Client disconnected:", addr)


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen()

print("Cafe server is running...")

while True:
    connection, addr = server.accept()

    client_thread = threading.Thread(
        target=handle_client,
        args=(connection, addr)
    )

    client_thread.start()

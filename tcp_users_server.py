import socket

HOST = "localhost"
PORT = 12345

messages = []  # Список для хранения всех сообщений

# Создаём TCP-сокет
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(10)  # Очередь до 10 подключений

print(f"TCP-сервер запущен на {HOST}:{PORT}")

while True:
    client_socket, client_addr = server_socket.accept()
    print(f"Пользователь с адресом: {client_addr} подключился к серверу")

    data = client_socket.recv(1024).decode()
    print(f"Пользователь с адресом: {client_addr} отправил сообщение: {data}")

    messages.append(data)  # Сохраняем сообщение в историю
    client_socket.send("\n".join(messages).encode())  # Отправляем всю историю

    client_socket.close()
import socket

HOST = "localhost"
PORT = 12345

# Создаём клиентский TCP-сокет
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

# Отправляем сообщение серверу
client_socket.send("Привет, сервер!".encode())

# Получаем ответ (всю историю сообщений)
print(client_socket.recv(1024).decode())

# Закрываем соединение
client_socket.close()
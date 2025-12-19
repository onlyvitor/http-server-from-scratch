import socket

host = "0.0.0.0"
port = 55555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((host, port))
server.listen()

print("Server listening...")

while True:
    connection, address = server.accept()
    request = connection.recv(1024).decode()
    print(f"Received request:\n{request}")

    response = "HTTP/1.0 200 OK\r\n\r\nHello World"
    connection.sendall(response.encode())

    connection.close()

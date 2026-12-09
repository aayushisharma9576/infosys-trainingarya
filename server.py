
import socket

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = socket.gethostname()
    port = 12345

    server_socket.bind((host, port))
    server_socket.listen(1)

    print("Server is listening...")

    conn, addr = server_socket.accept()
    print("Connected by:", addr)

    message = conn.recv(1024).decode('utf-8')
    print("Message from client:", message)

    response = "Hello, Client! Message received."
    conn.send(response.encode('utf-8'))

    conn.close()
    server_socket.close()


if __name__ == "__main__":
    start_server()

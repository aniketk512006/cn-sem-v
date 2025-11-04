# tcp_server.py
import socket

# Create a TCP/IP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to an address and port
server_socket.bind(('localhost', 12345))
server_socket.listen(2)

print("Server is listening on port 12345...")

# Accept a connection
conn, addr = server_socket.accept()
print(f"Connected by {addr}")

# Receive data from client
data = conn.recv(1024).decode()
print("Client says:", data)

# Send a response
conn.sendall("Hello Client! Message received.".encode())

# Close connection
conn.close()

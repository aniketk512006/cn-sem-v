import socket

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to localhost and a port
server_socket.bind(('localhost', 12345))
server_socket.listen(1)
print("Server is listening on port 12345...")

# Accept client connection
conn, addr = server_socket.accept()
print(f"Connected to client: {addr}")

# Receive data from client
data = conn.recv(1024).decode()
print(f"Received from client: {data}")

# Reverse the string
reversed_data = data[::-1]

# Send reversed string back to client
conn.send(reversed_data.encode())

# Close connection
conn.close()

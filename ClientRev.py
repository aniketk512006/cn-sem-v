import socket

# Create socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect(('localhost', 12345))

# Input from user
message = input("Enter a string to reverse: ")

# Send message to server
client_socket.send(message.encode())

# Receive reversed string from server
data = client_socket.recv(1024).decode()
print(f"Reversed string from server: {data}")

# Close connection
client_socket.close()

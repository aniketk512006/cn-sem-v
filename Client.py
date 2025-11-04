# tcp_client.py
import socket

# Create a TCP/IP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	#AF_INET stands for Address Family – Internet.
	#It tells the socket to use:
		#IPv4 addresses (like 192.168.1.1)
		#Typically used with domain names or IP addresses.
	#SOCK_STREAM specifies the type of socket : reliable,stream-based communication.

# Connect to server
client_socket.connect(('localhost', 12345))

# Send message to server
client_socket.sendall("Hello Server!".encode())

# Receive response from server
data = client_socket.recv(1024).decode()
print("Server says:", data)

# Close connection
client_socket.close()

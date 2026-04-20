import socket 

HOST = 'localhost'

PORT = 8080


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socket:
    socket.connect((HOST, PORT))

# Data is exchanged as well

    socket.sendall('Hey, this is a simple HTTP server')

    # client waits for the server's response and save 

    raw_data = socket.recv(1024)

print(raw_data)
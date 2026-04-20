import socket


HOST = 'localhost'

PORT = 8080
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:

    server.bind((HOST, PORT))
    server.listen(5)

    print('server is ready for connection')

    client_socket, client_address = server.accept()
    
    # Now Data needs to be exchanged between the server and the client

    with client_socket:
        print(f"Connected by {client_address}")
        while True:
            raw_data = client_socket.recv(1024)
            if not raw_data:
                break

            client_socket.sendall(raw_data)
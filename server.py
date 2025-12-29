import socket

# host and port definition
HOST = '127.0.0.1' # 127.0.0.1 is localhost/loopback address, the computer itself
PORT = 12345 # ports above 1023 are recommended for non-admin

# socket construction
# AF_INET = IPv4
# SOCK_STREAM = TCP protocol
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT)) # server = address + port
server.listen() # enable server to accept connection

print(f"TCP Server listening on {HOST}:{PORT}...")

conn, addr = server.accept() # server waits until client connects
print(f"Connected by {addr}")

try:
    while True:
        data = conn.recv(1024)

        if not data:
            break
        
        message = data.decode()
        print("Client:", message)

except KeyboardInterrupt:
    print("\nServer stopped by user")

conn.close()
server.close()
import socket

# These must match the server settings
HOST = '127.0.0.1'
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # socket construction

try:
    client.connect((HOST, PORT))
    print("Connected to the server! Type 'exit' to quit.")

    while True:
        msg = input()

        if msg == "exit":
            break

        client.sendall(msg.encode())

except KeyboardInterrupt:
    print("\nClient closed by user")
except:
    print("Could not connect to the server")

client.close()

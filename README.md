# TCP/IP Client-Server

Simple TCP client and server built with Python’s socket library to demonstrate basic network communication.

This project was created for learning purposes.

---

## How to run

- Start the server first in one terminal (`python server.py`)
- Start the client in another terminal (`python client.py`)

---

## How it works

- The server listens on an IP address and port
- The client connects to the server and sends messages
- Communication can run:
  - on the same machine, using 127.0.0.1 and different terminals
  - on different machines, by changing the server IP and port

---

## Notes

- The port number is greater than 1023 to avoid conflicts with system-reserved (privileged) ports

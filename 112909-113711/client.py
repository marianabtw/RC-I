import socket
import signal
import sys

def signal_handler(sig, frame):
    print('\nDone!')
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)
print('Press Ctrl+C to exit...')

ip_addr = "127.0.0.1"
tcp_port = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

sock.connect((ip_addr, tcp_port))

print("Connected to the game server!")

try:
    while True:
        server_message = sock.recv(1024).decode()
        print("Server:", server_message)
        
        if "Congratulations" in server_message:
            input("Press Enter to exit the game...")
            break

        user_input = input("Your guess: ")
        sock.send(user_input.encode())
except (socket.timeout, socket.error):
    print("Server error. Done!")
finally:
    sock.close()
    print("Connection closed.")

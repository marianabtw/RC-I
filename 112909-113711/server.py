import socket
import threading
import signal
import sys
import random

def signal_handler(sig, frame):
    print('\nDone!')
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)
print('Press Ctrl+C to exit...')

def handle_client_connection(client_socket, address):
    print('Accepted connection from {}:{}'.format(address[0], address[1]))
    
    number_to_guess = random.randint(1, 100)
    attempts = 0
    client_info = f"{address[0]}:{address[1]}"
    
    try:
        client_socket.send("Hello! What about you try to guess the number I'm thinking of?".encode())
        while True:
            guess = client_socket.recv(1024).decode()
            
            if not guess:
                break
            
            attempts += 1
            try:
                guess = int(guess)
                if guess < number_to_guess:
                    client_socket.send("Too low! Try again.".encode())
                elif guess > number_to_guess:
                    client_socket.send("Too high! Try again.".encode())
                else:
                    client_socket.send(f"Congratulations! You guessed the number in {attempts} attempts.".encode())
                    print(f"{client_info} guessed the number in {attempts} attempts.")
                    break
            except ValueError:
                client_socket.send("Invalid input. Please enter a number.".encode())
    except (socket.timeout, socket.error):
        print(f"Connection with {client_info} ended unexpectedly.")
    finally:
        client_socket.close()
        print(f"Connection with {client_info} closed.")

ip_addr = "0.0.0.0"
tcp_port = 5005

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((ip_addr, tcp_port))
server.listen(5)  # max backlog of connections

print('Listening on {}:{}'.format(ip_addr, tcp_port))

while True:
    client_sock, address = server.accept()
    client_handler = threading.Thread(target=handle_client_connection, args=(client_sock, address), daemon=True)
    client_handler.start()

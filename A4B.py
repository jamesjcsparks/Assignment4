# Program Name: ProgramB.py
# Student Name: Jc Sparks
# Assignment Number: 4
# Due Date: xx/xx/20XX
# Purpose: This program waits for a client (Program A), receives a string,
# converts it to uppercase, displays it, and sends it back.
# Resources: Python socket documentation, lecture slides

import socket

def run_server():
    host = "127.0.0.1"
    port = 50001

    # Create server socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind and listen
    server.bind((host, port))
    server.listen(1)

    print("Program B is up and waiting for a connection...\n")

    connection, address = server.accept()
    print(f"Connected to client at {address}")

    try:
        # Receive message
        message = connection.recv(1024).decode()

        # Process message
        processed = message.upper()

        # Display result
        print(f"Original: {message}")
        print(f"Uppercase: {processed}")

        # Send back to client
        connection.sendall(processed.encode())

    except Exception as e:
        print("Error occurred:", e)

    finally:
        connection.close()
        server.close()
        print("\nServer shutting down.")

# Run the server
run_server()
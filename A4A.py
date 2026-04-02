# Program Name: ProgramA.py
# Student Name: Jc Sparks
# Assignment Number: 4
# Due Date: xx/xx/20XX
# Purpose: This program asks the user for input, sends it to a server (Program B),
# waits for a processed response, and displays the result.
# Resources: Python socket documentation, lecture slides

import socket

def start_client():
    host = "127.0.0.1"
    port = 50001   # slightly different port to avoid conflicts

    try:
        # Create client socket
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        print("Connecting to Program B...")
        client.connect((host, port))

        # Get user input
        user_text = input("Type something to send: ").strip()

        # Send data
        client.sendall(user_text.encode())

        # Receive response
        reply = client.recv(1024).decode()

        print(f"Response from Program B: {reply}")

    except Exception as e:
        print("Connection error:", e)

    finally:
        client.close()
        print("Connection closed.")

# Run the client
start_client()
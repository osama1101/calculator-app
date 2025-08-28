import socket

PORT = 5050
HEADER = 64
FORMAT = "utf-8"
# SERVER = socket.gethostbyname(socket.gethostname())
SERVER = "10.0.0.194"
DISCONNECT_MESSAGE = "!DISCONNECT"
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

def send(msg):
    message = msg.encode(FORMAT)
    msg_length = len(message)
    send_length = str(msg_length).encode(FORMAT)
    send_length += b' ' * (HEADER - len(send_length))
    client.send(send_length)
    client.send(message)
    
    # Receive response
    msg_length = client.recv(HEADER).decode(FORMAT)
    if msg_length:
        msg_length = int(msg_length)
        response = client.recv(msg_length).decode(FORMAT)
        return response
    return None

# Calculator client
print("Calculator Client")
print("Enter expressions or 'quit' to exit")

while True:
    expression = input("Enter expression: ")
    if expression.lower() == 'quit':
        send(DISCONNECT_MESSAGE)
        break
    
    response = send(f"CALC:{expression}")
    if response:
        print(response)

client.close()
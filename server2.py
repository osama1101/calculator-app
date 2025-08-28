import socket
import threading
from flask import Flask, render_template, request, jsonify
from main import tokenize_exp, scanToken, parse_exp
import os

# Socket server configuration
SOCKET_PORT = 5050
WEB_PORT = 8080
HEADER = 64
FORMAT = "utf-8"
# # SERVER = socket.gethostbyname(socket.gethostname())
# SERVER = "10.0.0.194"
DISCONNECT_MESSAGE = "!DISCONNECT"

def get_local_ip():
    """Get the local IP address that's connected to the network"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

SERVER = get_local_ip()

# Global variables for parser
tokens = []
current_index = 0
nextToken = ""

# Flask app
app = Flask(__name__)

def calculate_expression(expression):
    """Process a calculator expression and return the result"""
    try:
        global tokens, current_index, nextToken
        tokens = []
        current_index = 0
        nextToken = ""
        
        tokenize_exp(expression)
        scanToken()
        resultTree = parse_exp()
        
        if resultTree is not None:
            result = resultTree.evaluate()
            return f"Result: {result}"
        else:
            return "Error: Could not parse expression"
    except Exception as e:
        return f"Error: {e}"

# Socket server functions
def send_message(conn, msg):
    """Send a message back to the client using the protocol"""
    message = msg.encode(FORMAT)
    msg_length = len(message)
    send_length = str(msg_length).encode(FORMAT)
    send_length += b' ' * (HEADER - len(send_length))
    conn.send(send_length)
    conn.send(message)

def handle_socket_client(conn, addr):
    print(f"[NEW SOCKET CONNECTION] {addr} connected.")
    connected = True
    while connected:
        msg_length = conn.recv(HEADER).decode(FORMAT)
        if msg_length:
            msg_length = int(msg_length)
            msg = conn.recv(msg_length).decode(FORMAT)
            
            if msg == DISCONNECT_MESSAGE:
                connected = False
            elif msg.startswith("CALC:"):
                expression = msg[5:]
                result = calculate_expression(expression)
                send_message(conn, result)
            else:
                print(f"{addr} {msg}")
                send_message(conn, f"Echo: {msg}")
    conn.close()

def socket_server_thread():
    """Run the socket server in a separate thread"""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER, SOCKET_PORT))
    server_socket.listen()
    print(f"[SOCKET SERVER] Listening on {SERVER}:{SOCKET_PORT}")
    
    while True:
        conn, addr = server_socket.accept()
        thread = threading.Thread(target=handle_socket_client, args=(conn, addr))
        thread.start()

# Flask routes
@app.route('/')
def home():
    return render_template('web_calculator.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        expression = data['expression']
        result = calculate_expression(expression)
        
        if result.startswith("Result: "):
            result_value = result.replace("Result: ", "")
            return jsonify({'result': result_value, 'error': None})
        elif result.startswith("Error: "):
            error_message = result.replace("Error: ", "")
            return jsonify({'result': None, 'error': error_message})
        else:
            return jsonify({'result': result, 'error': None})
    except Exception as e:
        return jsonify({'result': None, 'error': str(e)})

def main():
    # Start socket server in a separate thread
    socket_thread = threading.Thread(target=socket_server_thread)
    socket_thread.daemon = True  # Thread will close when main program exits
    socket_thread.start()
    
    # Start Flask web server in the main thread
    print(f"[WEB SERVER] Starting on {SERVER}:{WEB_PORT}")
    print(f"[WEB ACCESS] http://localhost:{WEB_PORT}")
    print(f"[NETWORK ACCESS] http://{SERVER}:{WEB_PORT}")
    
    app.run(host='0.0.0.0', port=WEB_PORT, debug=False)  # debug=False for production

if __name__ == '__main__':
    main()
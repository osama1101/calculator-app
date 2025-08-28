import socket
import tkinter as tk
from tkinter import messagebox

PORT = 5050
HEADER = 64
FORMAT = "utf-8"
# SERVER = socket.gethostbyname(socket.gethostname())
SERVER = "10.0.0.194"
DISCONNECT_MESSAGE = "!DISCONNECT"
ADDR = (SERVER, PORT)

class CalculatorClient:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Network Calculator")
        
        # Create GUI elements
        self.expression_entry = tk.Entry(self.root, width=30)
        self.expression_entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)
        
        # Calculator buttons
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '(', ')', '+'
        ]
        
        row = 1
        col = 0
        for button in buttons:
            tk.Button(self.root, text=button, width=5, 
                     command=lambda b=button: self.add_to_expression(b)).grid(row=row, column=col)
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        tk.Button(self.root, text="=", width=5, command=self.calculate).grid(row=row, column=0, columnspan=2)
        tk.Button(self.root, text="C", width=5, command=self.clear).grid(row=row, column=2, columnspan=2)
        
        self.result_label = tk.Label(self.root, text="Result: ")
        self.result_label.grid(row=row+1, column=0, columnspan=4, pady=10)
        
        # Connect to server
        try:
            self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client.connect(ADDR)
        except Exception as e:
            messagebox.showerror("Connection Error", f"Could not connect to server: {e}")
            self.root.destroy()
    
    def add_to_expression(self, value):
        current = self.expression_entry.get()
        self.expression_entry.delete(0, tk.END)
        self.expression_entry.insert(0, current + value)
    
    def clear(self):
        self.expression_entry.delete(0, tk.END)
        self.result_label.config(text="Result: ")
    
    def send_and_receive(self, msg):
        message = msg.encode(FORMAT)
        msg_length = len(message)
        send_length = str(msg_length).encode(FORMAT)
        send_length += b' ' * (HEADER - len(send_length))
        self.client.send(send_length)
        self.client.send(message)
        
        # Receive response
        msg_length = self.client.recv(HEADER).decode(FORMAT)
        if msg_length:
            msg_length = int(msg_length)
            response = self.client.recv(msg_length).decode(FORMAT)
            return response
        return None
    
    def calculate(self):
        expression = self.expression_entry.get()
        if expression:
            response = self.send_and_receive(f"CALC:{expression}")
            if response:
                self.result_label.config(text=response)
    
    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        self.send_and_receive(DISCONNECT_MESSAGE)
        self.client.close()
        self.root.destroy()

if __name__ == "__main__":
    app = CalculatorClient()
    app.run()
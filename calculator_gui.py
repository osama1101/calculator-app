import tkinter as tk
from main import tokenize_exp, scanToken, parse_exp

# Global variables
tokens = []
current_index = 0
nextToken = ""

def add_to_expression(symbol):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + symbol)

def clear_expression():
    entry.delete(0, tk.END)

def calculate():
    expression = entry.get()
    
    try:
        # Reset parser state
        global tokens, current_index
        tokens = []
        current_index = 0
        
        # Process the expression
        tokenize_exp(expression)
        scanToken()
        resultTree = parse_exp()
        
        if resultTree is not None:
            result = resultTree.evaluate()
            result_label.config(text=f"Result: {result}")
        else:
            result_label.config(text="Error: Could not parse expression")
    except Exception as e:
        result_label.config(text=f"Error: {e}")

# Create the main window
root = tk.Tk()
root.title("Calculator")

# Create input field
entry = tk.Entry(root, width=30)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Create number buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '(', ')', '+'
]

row = 1
col = 0
for button in buttons:
    tk.Button(root, text=button, width=5, 
             command=lambda b=button: add_to_expression(b)).grid(row=row, column=col)
    col += 1
    if col > 3:
        col = 0
        row += 1

# Create calculate and clear buttons
tk.Button(root, text="=", width=5, command=calculate).grid(row=row, column=0, columnspan=2)
tk.Button(root, text="C", width=5, command=clear_expression).grid(row=row, column=2, columnspan=2)

# Create result display
result_label = tk.Label(root, text="Result: ")
result_label.grid(row=row+1, column=0, columnspan=4, pady=10)

# Start the GUI
if __name__ == "__main__":
    root.mainloop()
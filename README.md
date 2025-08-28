# Network Calculator

A multi-interface calculator with a custom-built expression parser and network capabilities.

## Features
- Custom expression parser (recursive descent + AST evaluation)  
- Web interface (Flask, port 8080)  
- Socket client support (TCP, port 5050)  
- Multi-threaded server handling multiple connections  

## Supported Operations
- Arithmetic: `+ - * /`  
- Parentheses `(` `)`  
- Unary negation: `-5`  
- Complex expressions like `((10+5)*3+7)/(9-2)+15*4` 
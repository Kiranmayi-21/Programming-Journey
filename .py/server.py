import socket 
# Create a TCP/IP socket 
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
server.bind(('127.0.0.1', 12345))  # Bind to localhost and port 
server.listen(1)                   # Listen for incoming connections 
print("Server listening on 127.0.0.1:12345...") 
 
conn, addr = server.accept()       # Accept a connection 
print("Connected by", addr) 
 
data = conn.recv(1024)             # Receive data from client 
print("Client says:", data.decode()) 
 
conn.send(b"Hello, Client!")       # Send response 
conn.close() 
server.close()

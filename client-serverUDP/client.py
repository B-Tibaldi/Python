#client.py
 
#!/usr/bin/python
 
import socket
 
s = socket.socket()
host = socket.gethostname()
port = 12345
 
s.connect((host,port))
data = s.recv(1024)
print(data.decode())
while True:

    data = s.recv(1024)
    if (data.decode() == "SAIR"):
            break
    print('Servidor> ', data.decode())
    msg = input ("Cliente> ")
    s.send(msg.encode())
s.close()
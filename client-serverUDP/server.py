#server.py
#!/urs/bin/python

import socket
s = socket.socket()
host = socket.gethostname()
port = 12345
s.bind((host,port))

s.listen (5)
print('Server is open')
while True:
    c, addr = s.accept()
    print('Got connection from', addr)
    c.send('Thank you for connecting'.encode())
    
    msg = input ("Servidor> ")
    c.send(msg.encode())
    while True:
        data = c.recv(1024)
        if (data.decode() == 'SAIR'):
            break
        print('Cliente> ', data.decode())
        msg = input ("Servidor> ")
        c.send(msg.encode())
    c.close()
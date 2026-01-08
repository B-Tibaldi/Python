import socket
import threading 

host = socket.gethostname()
port = 12345

clientes = []
clientes_lock = threading.Lock()


def iniciar_server():
    s = socket.socket()
    s.bind((host, port))

    s.listen(5)

    try:
        while True:
            conexao, endereco = s.accept()
            thread_cliente = threading.Thread(target = cliente_config, args=(conexao, endereco))
            thread_cliente.daemon = True
            thread_cliente.start()

    except KeyboardInterrupt:
        print("\n[Sevidor] encerrado")

    finally:
        with clientes_lock:
            for c in clientes:
                c.close()
        s.close()

def cliente_config(conexao, endereco):
    print(f"[Servidor] Nova conexão de {endereco}")

    with clientes_lock:
        clientes.append(conexao)
    
    try:
        while True:
            data = conexao.recv(1024)

            if not data:
                break
            print('Cliente {endereco}> ', data.decode())
            mensagem_config(data, conexao)
    
    finally:
        with clientes_lock:
            remover_cliente(conexao)
        print(f"[Servidor] Cliente {endereco} desconectado.")


def remover_cliente(conexao):
    if conexao in clientes:
        clientes.remove(conexao)
        conexao.close()
        print("[Servidor] conexão fechada.")

def mensagem_config (mensagem, conexao):
    with clientes_lock:
        for cliente in clientes:
            if cliente != conexao:
                try:
                    cliente.send(mensagem)
                except socket.error:
                    remover_cliente(cliente)

if __name__ == "__main__":
    iniciar_server()
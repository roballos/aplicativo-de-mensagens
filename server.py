import socket as s
import threading as th

# clientes conectados
clients = []
# enviar mensagem pra todos os clientes
def broadcast(mensagem, remetente):
    for client in clients[:]:
        if client != remetente:
            try:
                client.send(mensagem)
            except:
                clients.remove(client)

# gerencia as conexoes 
def gerenciamento(conexao, endereco):
    print(f"Nova Conexão: {endereco}")
    while True:
        # tenta receber dados do cliente
        try:
            dados = conexao.recv(1024)
            # se para de receber dados, sai do loop
            if not dados:
                break
            # se nao, envia a mensagem para todos os clientes
            broadcast(dados, conexao)
        except:
            break
    # quando sai do loop, remove o cliente da lista e fecha a conexao
    print(f"{endereco} DESCONECTADO")
    clients.remove(conexao)
    conexao.close()

# funcao principal, abre o servidor e fica escutando por novas conexoes.
def iniciar_servidor():
    
    SERVER_IP = s.gethostbyname(s.gethostname())
    sock = s.socket(s.AF_INET, s.SOCK_STREAM)
    # linka o servidor no ip atual do computador e na porta 5050
    sock.bind(('0.0.0.0', 5050))
    sock.listen()
    print("Servidor Online")

    # aceita novas conexoes e cria uma thread para cada cliente
    while True:
        # fica esperando pra aceitar o cliente
        conexao, endereco = sock.accept()
        # conexao é o socket do cliente, endereco é uma tupla (ip, porta)
        clients.append(conexao)

        # usa a funcao gerenciamento com os parametros enviados pelo cliente
        # quando ele se conecta (conexao, endereco = sock.accept()),
        # para cada cliente conectado.
        thread = th.Thread(target=gerenciamento, args=(conexao, endereco))
        thread.start()

iniciar_servidor()

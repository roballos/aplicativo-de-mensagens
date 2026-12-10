import socket as s
import threading as th

# clientes conectados e dicionario que guarda o nome de cada conexao
clients = []
nomes = {}

# enviar mensagem pra todos os clientes
def broadcast(mensagem, remetente=None):
    for client in clients[:]:
        if client != remetente:
            try:
                client.send(mensagem)
            except:
                clients.remove(client)

# gerencia as conexoes
def gerenciamento(conexao, endereco):
    print(f"Nova Conexão: {endereco}")
    try:
        # a primeira coisa que o cliente manda ao conectar é o nome dele
        nome = conexao.recv(1024).decode('utf-8')
        if not nome:
            return
        
        # salva o nome ligado a essa conexao e avisa os outros
        nomes[conexao] = nome
        broadcast(f"🟢 {nome} entrou no chat".encode('utf-8'), conexao)

        while True:
            # tenta receber dados do cliente
            dados = conexao.recv(1024)
            # se para de receber dados, sai do loop
            if not dados:
                break
            # se nao, envia a mensagem para todos os clientes
            broadcast(dados, conexao)
    except:
        pass
    finally:
        # quando sai do loop, avisa que saiu, remove da lista e fecha a conexao
        nome_saiu = nomes.pop(conexao, None)
        if nome_saiu:
            broadcast(f"🔴 {nome_saiu} saiu do chat".encode('utf-8'))
        
        print(f"{endereco} DESCONECTADO")
        if conexao in clients:
            clients.remove(conexao)
        conexao.close()

# funcao principal, abre o servidor e fica escutando por novas conexoes.
def iniciar_servidor():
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

        # cria uma thread para gerenciar esse cliente
        thread = th.Thread(target=gerenciamento, args=(conexao, endereco))
        thread.start()

iniciar_servidor()
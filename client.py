import socket as s
import threading as th

# funcao que recebe as mensagens do servidor e imprime na tela
def ReceberMensagem(sock):
    while True:
        # tenta receber a mensagem do servidor
        try:
            resposta = sock.recv(1024).decode('utf-8')
            # se a resposta for vazia, significa que o servidor encerrou a conexão
            if not resposta:
                print("Conexão encerrada.")
                break
            # imprime a resposta na tela, sobrescrevendo a linha do input
            print(f"\r{resposta}\n{nome}: ", end="")
        except:
            print("\nConexão perdida com o servidor")
            break

# c é client. variavel que representa o socket do cliente
c = s.socket(s.AF_INET, s.SOCK_STREAM)
# COLOCAR IP  ↓ ↓ SERVIDOR
ip = input("Digite o IP do servidor: ")
porta = int(input("Digite a porta do servidor: "))
c.connect((ip, porta))
print("Conectado")

nome = input("Insira o seu nome: ")

# recebe as mensagens do servidor em uma thread
thread_receber = th.Thread(target=ReceberMensagem, args=(c,), daemon=True)
thread_receber.start()

while True:
    message = input(f"{nome}: ")
    if message == "":
        continue
    c.send(f"{nome}: {message}".encode('utf-8'))





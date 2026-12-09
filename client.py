import socket as s
import threading as th

# funcao que recebe as mensagens do servidor e imprime na tela
def ReceberMensagem(sock):
    while True:
        try:
            resposta = sock.recv(1024).decode('utf-8')
            if not resposta:
                print("Conexão encerrada.")
                break
            print(f"\r{resposta}\n{nome}: ", end="")
        except:
            print("\nConexão perdida com o servidor")
            break

# c é client. variavel que representa o socket do cliente
c = s.socket(s.AF_INET, s.SOCK_STREAM)
# COLOCAR IP  ↓ ↓ SERVIDOR
ip = input("Digite o IP do servidor: ")
c.connect((ip, 5050))
print("Conectado")

nome = input("Insira o seu nome: ")

thread_receber = th.Thread(target=ReceberMensagem, args=(c,), daemon=True)
thread_receber.start()

while True:
    message = input(f"{nome}: ")
    if message == "":
        continue
    c.send(f"{nome}: {message}".encode('utf-8'))





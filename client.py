import socket as s
import threading as th
import tkinter as tk
from tkinter import simpledialog
from datetime import datetime

# cores da interface
COR_TOPO = "#075E54"
COR_FUNDO = "#EFEAE2"
COR_MEU_BALAO = "#D9FDD3"
COR_OUTRO_BALAO = "#FFFFFF"
COR_BOTAO = "#00A884"
COR_NOME = "#008069"

# cria a janela principal do chat
janela = tk.Tk()
janela.title("Chat Global")
janela.geometry("380x540")
janela.config(bg=COR_FUNDO)
janela.resizable(False, False)

# abre uma caixinha perguntando o nome antes de usar o chat
nome = simpledialog.askstring("Nome", "Insira o seu nome:", parent=janela)
if not nome:
    nome = "Anônimo"

# c é client. variavel que representa o socket do cliente
c = s.socket(s.AF_INET, s.SOCK_STREAM)
# COLOCAR IP  ↓ ↓ SERVIDOR
c.connect(("lr-portion.tun.ply.gg", 49059))

# envia o nome para o servidor assim que conecta
c.send(nome.encode('utf-8'))

# funcao que desenha o balao da mensagem na tela
def adicionar_balao(texto, sou_eu):
    # pega a hora atual
    hora = datetime.now().strftime("%H:%M")
    # se fui eu que mandei, fica verde na direita. se nao, fica branco na esquerda
    cor = COR_MEU_BALAO if sou_eu else COR_OUTRO_BALAO
    lado = "e" if sou_eu else "w"

    # cria a caixinha do balao
    balao = tk.Frame(area_mensagens, bg=cor, padx=10, pady=6)
    balao.pack(anchor=lado, pady=4, padx=10)

    # se for mensagem de outra pessoa no formato "Nome: mensagem", separa o nome
    if not sou_eu and ": " in texto:
        remetente, conteudo = texto.split(": ", 1)
        # coloca o nome da pessoa pequeno em cima da mensagem
        tk.Label(
            balao, text=remetente, bg=cor, fg=COR_NOME,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")
    else:
        conteudo = texto

    # coloca o texto da mensagem dentro do balao
    tk.Label(
        balao, text=conteudo, bg=cor, fg="#111B21",
        font=("Segoe UI", 10), wraplength=240, justify="left"
    ).pack(anchor="w")

    # coloca a hora no canto do balao
    tk.Label(
        balao, text=hora, bg=cor, fg="#667781",
        font=("Segoe UI", 8)
    ).pack(anchor="e")

    # desce a barra de rolagem automaticamente pra ultima mensagem
    janela.update_idletasks()
    canvas.yview_moveto(1.0)

# funcao que pega o texto digitado e envia para o servidor
def enviar(event=None):
    # pega o que foi escrito na caixa de texto
    mensagem = entrada.get().strip()
    # se nao estiver vazio, envia pro servidor e mostra na tela
    if mensagem:
        c.send(f"{nome}: {mensagem}".encode('utf-8'))
        adicionar_balao(mensagem, sou_eu=True)
        # limpa a caixa de texto depois de enviar
        entrada.delete(0, tk.END)

# funcao que recebe as mensagens do servidor e coloca na tela
def ReceberMensagem(sock):
    while True:
        # tenta receber a mensagem do servidor
        try:
            resposta = sock.recv(1024).decode('utf-8')
            # se a resposta for vazia, significa que o servidor encerrou a conexão
            if not resposta:
                adicionar_balao("Conexão encerrada.", sou_eu=False)
                break
            # mostra a mensagem recebida na tela
            adicionar_balao(resposta, sou_eu=False)
        except:
            break

# funcoes simples para atualizar a barra de rolagem do chat
def atualizar_rolagem(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

def ajustar_largura(event):
    canvas.itemconfig(janela_canvas, width=event.width)

# funcao que fecha o socket e a janela ao clicar no X
def ao_fechar():
    c.close()
    janela.destroy()

# parte de cima da janela (cabeçalho)
topo = tk.Frame(janela, bg=COR_TOPO, height=55)
topo.pack(fill="x")
topo.pack_propagate(False)

tk.Label(
    topo, text=f"💬 Chat Global ({nome})", bg=COR_TOPO, fg="white",
    font=("Segoe UI", 12, "bold")
).pack(side="left", padx=15, pady=15)

# parte de baixo da janela (onde digita e aperta enviar)
barra = tk.Frame(janela, bg=COR_FUNDO, padx=10, pady=10)
barra.pack(side="bottom", fill="x")

# caixa onde o usuario digita a mensagem
entrada = tk.Entry(barra, font=("Segoe UI", 11), relief="flat")
entrada.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
# faz a tecla Enter enviar a mensagem
entrada.bind("<Return>", enviar)
entrada.focus()

# botao de enviar
tk.Button(
    barra, text="➤", bg=COR_BOTAO, fg="white", font=("Segoe UI", 12, "bold"),
    relief="flat", width=3, cursor="hand2", command=enviar
).pack(side="right")

# area do meio onde aparecem as mensagens com barra de rolagem
canvas = tk.Canvas(janela, bg=COR_FUNDO, highlightthickness=0)
scrollbar = tk.Scrollbar(janela, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

# frame dentro do canvas que guarda os baloes
area_mensagens = tk.Frame(canvas, bg=COR_FUNDO)
janela_canvas = canvas.create_window((0, 0), window=area_mensagens, anchor="nw")

# conecta as funcoes da barra de rolagem
area_mensagens.bind("<Configure>", atualizar_rolagem)
canvas.bind("<Configure>", ajustar_largura)

# avisa o tkinter para usar nossa funcao quando clicar no X
janela.protocol("WM_DELETE_WINDOW", ao_fechar)

# recebe as mensagens do servidor em uma thread
thread_receber = th.Thread(target=ReceberMensagem, args=(c,), daemon=True)
thread_receber.start()

# mantem a janela aberta rodando
janela.mainloop()
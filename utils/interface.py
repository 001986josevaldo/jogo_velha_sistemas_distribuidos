import tkinter as tk
from tkinter import messagebox

class InterfaceJogo:
    def __init__(self, root, callback_clique):
        self.root = root
        # Esta função será chamada sempre que um botão for clicado
        self.callback_clique = callback_clique 
        self.botoes = [[None for _ in range(3)] for _ in range(3)]
        self.criar_tabuleiro()

    def criar_tabuleiro(self):
        frame = tk.Frame(self.root)
        frame.pack()
        for i in range(3):
            for j in range(3):
                btn = tk.Button(frame, text="", font=('normal', 40, 'bold'), width=4, height=2,
                                command=lambda r=i, c=j: self.callback_clique(r, c))
                btn.grid(row=i, column=j)
                self.botoes[i][j] = btn

    def atualizar_botao(self, r, c, simbolo):
        self.botoes[r][c].config(text=simbolo)

    def obter_texto_botao(self, r, c):
        return self.botoes[r][c]['text']

    def atualizar_titulo(self, texto):
        self.root.title(texto)

    def exibir_mensagem(self, titulo, mensagem):
        messagebox.showinfo(titulo, mensagem)

    def exibir_erro(self, titulo, mensagem):
        messagebox.showerror(titulo, mensagem)

    def limpar_tabuleiro(self):
        for i in range(3):
            for j in range(3):
                self.botoes[i][j].config(text="")
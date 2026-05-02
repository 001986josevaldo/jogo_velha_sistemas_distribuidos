import tkinter as tk
from utils.controller import JogoDaVelhaController

if __name__ == "__main__":
    # 1. Cria a janela base do sistema operacional
    root = tk.Tk()
    
    # 2. Inicia o sistema entregando a janela para o Controller
    app = JogoDaVelhaController(root)
    
    # 3. Mantém o aplicativo aberto
    root.mainloop()
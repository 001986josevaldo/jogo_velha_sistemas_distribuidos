from .interface import InterfaceJogo
from .rede_tcp import ConexaoRede
from .rede_udp import ConexaoRedeUDP
from .logica import LogicaJogo

class JogoDaVelhaController:
    def __init__(self, root):
        self.root = root
        
        # Estado do jogo do ponto de vista do jogador local
        self.meu_turno = False
        self.meu_simbolo = ""
        self.simbolo_oponente = ""
        
        # Inicializando os Módulos (MVC)
        self.ui = InterfaceJogo(root, self.fazer_jogada)
        self.conexao = ConexaoRede()
        
        # ---------------- CONEXÃO ALTERNATIVA (UDP) ----------------
        #self.conexao = ConexaoRedeUDP() 
        self.logica = LogicaJogo() 
        
        # Inicia a Rede
        self.ui.atualizar_titulo("Conectando...")
        self.conexao.iniciar(
            callback_conectado=self.evento_conectado,
            callback_receber=self.evento_jogada_recebida,
            callback_erro=self.evento_erro_conexao
        )
        
        if self.conexao.eh_servidor:
            self.ui.atualizar_titulo("Aguardando o segundo jogador...")

    # --- Eventos da Rede ---
    def evento_conectado(self, eh_servidor):
        if eh_servidor:
            self.meu_simbolo = "X"
            self.simbolo_oponente = "O"
            self.meu_turno = True
        else:
            self.meu_simbolo = "O"
            self.simbolo_oponente = "X"
            self.meu_turno = False
            
        self.root.after(0, self.atualizar_status)

    def evento_jogada_recebida(self, r, c):
        self.logica.registrar_jogada(r, c, self.simbolo_oponente)
        self.root.after(0, self.ui.atualizar_botao, r, c, self.simbolo_oponente)
        self.meu_turno = True
        self.root.after(0, self.atualizar_status)
        self.root.after(0, self.checar_fim_de_jogo)

    def evento_erro_conexao(self):
        self.root.after(0, self.ui.exibir_erro, "Erro", "A conexão com o oponente foi perdida.")

    # --- Controle do Jogo ---
    def fazer_jogada(self, r, c):
        if self.meu_turno and self.logica.posicao_valida(r, c):
            self.logica.registrar_jogada(r, c, self.meu_simbolo)
            self.ui.atualizar_botao(r, c, self.meu_simbolo)
            
            sucesso = self.conexao.enviar_jogada(r, c)
            if not sucesso:
                self.ui.exibir_erro("Erro", "Conexão perdida.")
                return
            
            self.meu_turno = False
            self.atualizar_status()
            self.checar_fim_de_jogo()

    def atualizar_status(self):
        status = "Sua Vez" if self.meu_turno else "Aguarde o Oponente"
        self.ui.atualizar_titulo(f"Você é {self.meu_simbolo} ({status})")

    def checar_fim_de_jogo(self):
        resultado = self.logica.verificar_vencedor()
        
        if resultado == self.meu_simbolo:
            self.ui.exibir_mensagem("Fim de Jogo", "Parabéns, você venceu!")
            self.reiniciar_jogo()
        elif resultado == self.simbolo_oponente:
            self.ui.exibir_mensagem("Fim de Jogo", "Você perdeu!")
            self.reiniciar_jogo()
        elif resultado == "Empate":
            self.ui.exibir_mensagem("Fim de Jogo", "Deu Velha! Empate.")
            self.reiniciar_jogo()

    def reiniciar_jogo(self):
        self.logica.reiniciar_tabuleiro()
        self.ui.limpar_tabuleiro()
        self.atualizar_status()
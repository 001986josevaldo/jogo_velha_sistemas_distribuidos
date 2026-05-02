class LogicaJogo:
    def __init__(self):
        # Cria um tabuleiro 3x3 na memória
        self.tabuleiro = [["" for _ in range(3)] for _ in range(3)]

    def posicao_valida(self, r, c):
        return self.tabuleiro[r][c] == ""

    def registrar_jogada(self, r, c, simbolo):
        if self.posicao_valida(r, c):
            self.tabuleiro[r][c] = simbolo
            return True
        return False

    def verificar_vencedor(self):
        b = self.tabuleiro
        vencedor = None
        
        # Verifica Linhas e Colunas
        for i in range(3):
            if b[i][0] == b[i][1] == b[i][2] != "": vencedor = b[i][0]
            if b[0][i] == b[1][i] == b[2][i] != "": vencedor = b[0][i]
            
        # Verifica Diagonais
        if b[0][0] == b[1][1] == b[2][2] != "": vencedor = b[0][0]
        if b[0][2] == b[1][1] == b[2][0] != "": vencedor = b[0][2]

        # Verifica Empate
        empate = all(b[i][j] != "" for i in range(3) for j in range(3)) and vencedor is None

        if vencedor:
            return vencedor # Retorna "X" ou "O"
        elif empate:
            return "Empate"
        
        return None # Jogo continua

    def reiniciar_tabuleiro(self):
        self.tabuleiro = [["" for _ in range(3)] for _ in range(3)]
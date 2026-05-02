import socket
import threading

class ConexaoRede:
    def __init__(self, ip='127.0.0.1', porta=9999):
        self.ip = ip
        self.porta = porta
        self.socket_conn = None
        self.eh_servidor = False

    def iniciar(self, callback_conectado, callback_receber, callback_erro):
        self.callback_conectado = callback_conectado
        self.callback_receber = callback_receber
        self.callback_erro = callback_erro
        
        self.socket_conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        try:
            # Tenta conectar como CLIENTE
            self.socket_conn.connect((self.ip, self.porta))
            self.eh_servidor = False
            self.callback_conectado(False) # Informa que é cliente
            threading.Thread(target=self.escutar_rede, daemon=True).start()
            
        except ConnectionRefusedError:
            # Se falhou, vira SERVIDOR
            self.eh_servidor = True
            threading.Thread(target=self.hospedar_servidor, daemon=True).start()

    def hospedar_servidor(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(('0.0.0.0', self.porta))
        server.listen(1)
        
        self.socket_conn, addr = server.accept()
        self.callback_conectado(True) # Informa que é servidor e oponente entrou
        self.escutar_rede()

    def escutar_rede(self):
        while True:
            try:
                dados = self.socket_conn.recv(1024).decode('utf-8')
                if not dados:
                    break
                r, c = map(int, dados.split(','))
                self.callback_receber(r, c)
            except Exception as e:
                print("Conexão encerrada:", e)
                self.callback_erro()
                break

    def enviar_jogada(self, r, c):
        try:
            self.socket_conn.send(f"{r},{c}".encode('utf-8'))
            return True
        except:
            return False
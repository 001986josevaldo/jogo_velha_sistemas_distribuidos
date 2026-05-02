import socket
import threading

class ConexaoRedeUDP:
    def __init__(self, ip='127.0.0.1', porta=9999):
        self.ip = ip
        self.porta = porta
        # SOCK_DGRAM indica que usaremos o protocolo UDP
        self.socket_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.eh_servidor = False
        self.endereco_oponente = None

    def iniciar(self, callback_conectado, callback_receber, callback_erro):
        self.callback_conectado = callback_conectado
        self.callback_receber = callback_receber
        self.callback_erro = callback_erro
        
        try:
            # Tenta se fixar na porta principal. Se não der erro, sou o SERVIDOR.
            self.socket_udp.bind(('0.0.0.0', self.porta))
            self.eh_servidor = True
            # Fica aguardando o cliente mandar um "Oi" para descobrirmos a porta dele
            threading.Thread(target=self.aguardar_cliente, daemon=True).start()
            
        except OSError:
            # Se deu erro, a porta já está ocupada. Então sou o CLIENTE.
            self.eh_servidor = False
            self.endereco_oponente = (self.ip, self.porta)
            
            # Pega uma porta livre aleatória no sistema operacional (porta 0) para receber respostas
            self.socket_udp.bind(('0.0.0.0', 0)) 
            
            # Envia um pacote de "Apresentação" para o servidor
            self.socket_udp.sendto("HELLO".encode('utf-8'), self.endereco_oponente)
            
            self.callback_conectado(False) # Informa que é cliente
            threading.Thread(target=self.escutar_rede, daemon=True).start()

    def aguardar_cliente(self):
        # Servidor fica esperando o primeiro pacote do cliente para salvar seu endereço
        while True:
            try:
                dados, endereco = self.socket_udp.recvfrom(1024)
                if dados.decode('utf-8') == "HELLO":
                    self.endereco_oponente = endereco
                    self.callback_conectado(True) # Informa que servidor conectou
                    break
            except Exception:
                break
        
        # Assim que descobrir quem é o cliente, começa a escutar jogadas normais
        self.escutar_rede()

    def escutar_rede(self):
        while True:
            try:
                dados, endereco = self.socket_udp.recvfrom(1024)
                mensagem = dados.decode('utf-8')
                
                # Se for uma coordenada com vírgula (ex: "1,2")
                if mensagem and "," in mensagem:
                    r, c = map(int, mensagem.split(','))
                    self.callback_receber(r, c)
            except Exception as e:
                print("Conexão interrompida ou erro UDP:", e)
                self.callback_erro()
                break

    def enviar_jogada(self, r, c):
        if self.endereco_oponente:
            try:
                # No UDP precisamos sempre apontar para quem estamos enviando (sendto)
                self.socket_udp.sendto(f"{r},{c}".encode('utf-8'), self.endereco_oponente)
                return True
            except:
                return False
        return False
# Jogo da Velha Multiplayer (Sockets TCP / UDP) 🎮

Um projeto clássico de Jogo da Velha (Tic-Tac-Toe) desenvolvido em **Python**, com interface gráfica via **Tkinter** e comunicação em rede utilizando **Sockets**. O projeto demonstra a aplicação prática dos protocolos **TCP** e **UDP**, além de utilizar a arquitetura **MVC (Model-View-Controller)** para um código limpo e modularizado.

## 🚀 Funcionalidades

* **Multiplayer em Rede Local:** Jogue com outra pessoa na mesma máquina ou rede via Sockets.
* **Auto-Descoberta (Servidor/Cliente):** O jogo define automaticamente quem é o Servidor (jogador "X") e quem é o Cliente (jogador "O"). O primeiro a abrir hospeda a partida; o segundo se conecta.
* **Suporte a TCP e UDP:** O projeto conta com módulos separados para comunicação confiável (TCP) e comunicação via datagramas (UDP).
* **Arquitetura MVC:** O código é estritamente dividido em Lógica (Model), Interface Gráfica (View) e Controle/Rede (Controller).
* **Interface Gráfica (GUI):** Desenvolvida com a biblioteca nativa Tkinter, garantindo leveza e compatibilidade.

## 📁 Estrutura do Projeto

O projeto está organizado em pacotes para facilitar a manutenção:

```text
jogo_velha/
├── main.py                # Ponto de entrada (Lançador do aplicativo)
└── utils/                 # Pacote contendo os módulos MVC
    ├── controller.py      # Orquestrador (Conecta UI, Lógica e Rede)
    ├── interface.py       # (View) Desenho do tabuleiro e alertas Tkinter
    ├── logica.py          # (Model) Regras de vitória, empate e matriz do jogo
    ├── rede_tcp.py        # Módulo de Sockets usando TCP (Orientado à conexão)
    └── rede_udp.py        # Módulo de Sockets usando UDP (Sem conexão)
```


## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **Tkinter** (GUI)
* **Socket API** (Redes / Sistemas Distribuídos)
* **Threading** (Para escuta paralela de rede sem travar a interface)

## ⚙️ Como Executar

**Pré-requisito:** Ter o Python 3 instalado na sua máquina. Nenhuma biblioteca externa (`pip install`) é necessária, pois o projeto usa apenas bibliotecas padrão do Python.

* Clone o repositório:

  ```
  git clone https://github.com/001986josevaldo/jogo_velha_sistemas_distribuidos.git
  cd jogo_velha_sistemas_distribuidos
  ```
* Abra o primeiro terminal e inicie o primeiro jogador (ele assumirá o papel de Servidor / Jogador X):

  ```
  python3 main.py
  ```
* Abra um **segundo terminal** (na mesma pasta) e inicie o segundo jogador (ele assumirá o papel de Cliente / Jogador O):

  ```
  python3 main.py
  ```
* Agora é só jogar! O primeiro terminal ficará aguardando até que o segundo seja aberto.

## 🧠 Detalhes Acadêmicos

Este projeto foi desenvolvido como objeto de estudo para disciplinas de  **Sistemas Distribuídos / Redes de Computadores** .

* **Comunicação TCP:** Garante a entrega confiável dos pacotes (jogadas) na ordem correta, prevenindo a dessincronização do estado do jogo entre as duas telas. Utiliza a trindade `bind()`, `listen()` e `accept()`.
* **Comunicação UDP:** Utilizada de forma experimental através de um sistema de "Handshake" customizado para descobrir as portas abertas. Demonstra a troca de datagramas rápida via `sendto()` e `recvfrom()`.
* **Desacoplamento:** O uso da arquitetura MVC permite que a lógica de rede (`rede_tcp.py`) seja trocada sem causar nenhum impacto nas regras visuais ou de negócio do jogo.Desenvolvido por Josevaldo Moreira - Sinta-se à vontade para fazer um *fork* e contribuir!


Desenvolvido por Josevaldo Moreira - Sinta-se à vontade para fazer um *fork* e contribuir!

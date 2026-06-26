# Trânsito Seguro 

Um jogo interativo e educativo desenvolvido em Python utilizando a biblioteca **Pygame Zero**. O objetivo é desviar dos carros em movimento, coletar moedas e sobreviver respeitando (ou aproveitando) o ritmo do semáforo!

---

##  Como Jogar

O objetivo do jogo é acumular a maior pontuação possível coletando moedas e garantindo que os carros atravessem a tela em segurança, sem colidir com o jogador.

* **Movimentação:** Use as setas do teclado para mover o personagem.
* **Mecânica do Semáforo:** * 🟢 **Sinal Verde:** Os carros andam na velocidade normal (que aumenta conforme seus pontos).
  * 🔴 **Sinal Vermelho:** Os carros reduzem drasticamente a velocidade, facilitando a travessia e a coleta de moedas.
* **Game Over:** Se você perder todas as suas vidas, o jogo acaba. Pressione a barra de **ESPAÇO** para reiniciar a partida.

---

##  Funcionalidades

* **Sistema de Hitbox Preciso:** Ajustado para evitar colisões injustas com as bordas das imagens.
* **Dificuldade Progressiva:** A velocidade base dos carros aumenta a cada 5 pontos marcados.
* **Efeitos Sonoros e Música:** Suporte a música de fundo e sons de colisão/game over.
* **Persistência de Recordes:** Exibição do recorde atual gerenciado pelo jogo.

---

##  Estrutura do Projeto

Para que o jogo funcione corretamente com o código principal (`main.py`), certifique-se de manter a seguinte estrutura de pastas:

```text
├── classes/
│   ├── coin.py
│   ├── enemy.py
│   ├── game_manager.py
│   ├── player.py
│   └── traffic_light.py
├── images/
│   ├── background.png
│   └── [outras imagens dos atores...]
├── music/
│   └── tema.mp3
├── sounds/
│   ├── colisao.wav
│   └── game_over.wav
└── main.py (este arquivo principal)
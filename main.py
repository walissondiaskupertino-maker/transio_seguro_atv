# Importa a biblioteca principal do Pygame Zero
import pgzrun

# Importa as classes do jogo
from classes.player import Player
from classes.enemy import Enemy
from classes.traffic_light import TrafficLight
from classes.game_manager import GameManager
from classes.coin import Coin

# Importa recursos de som, música e teclado
from pgzero.builtins import music, sounds, keys, keyboard

# Configurações da janela do jogo
TITLE = "Trânsito Seguro"
WIDTH = 800
HEIGHT = 450

# Criação dos objetos principais
player = Player()                    # Jogador
traffic_light = TrafficLight(720, 50) # Semáforo
game_manager = GameManager()         # Gerencia pontuação e vidas
coin = Coin()                        # Moeda colecionável

# Velocidade inicial dos carros
nova_velocidade = 4

# Lista de carros inimigos
enemies = [
    Enemy(850, 295),
    Enemy(1100, 335),
    Enemy(1350, 375)
]

# Tenta tocar música de fundo
try:
    music.play('tema')
    music.set_volume(0.2)
except Exception:
    print("Dica: Adicione um arquivo 'tema.mp3' na pasta music para ter som de fundo!")

# Função executada várias vezes por segundo
def update():
    global nova_velocidade

    # Se o jogo acabou, não executa mais atualizações
    if game_manager.game_over:
        return

    # Atualiza jogador e semáforo
    player.update(keyboard)
    traffic_light.update()

    # Cria áreas de colisão mais precisas
    player_hitbox = player.actor._rect.inflate(-30, -45)
    coin_hitbox = coin.actor._rect.inflate(-4, -4)

    # Verifica colisão entre jogador e moeda
    if player_hitbox.colliderect(coin_hitbox):
        game_manager.add_coin()  # Soma moeda
        coin.collect()           # Reposiciona moeda

    # Aumenta velocidade conforme a pontuação
    velocidade_base = 4 + (game_manager.score // 5)

    # Se sinal estiver verde, carros andam normalmente
    if traffic_light.state == "GREEN":
        nova_velocidade = velocidade_base
    else:
        # No vermelho os carros ficam lentos
        nova_velocidade = 1

    # Atualiza todos os carros
    for enemy in enemies:
        enemy.speed = nova_velocidade

        # Guarda posição anterior
        pos_antiga = enemy.actor.x

        # Move o carro
        enemy.update()

        # Quando o carro atravessa a tela, ganha ponto
        if enemy.actor.x == 850 and pos_antiga < 0:
            game_manager.add_score()

        # Hitbox do carro
        enemy_hitbox = enemy.actor._rect.inflate(-15, -10)

        # Verifica colisão entre jogador e carro
        if player_hitbox.colliderect(enemy_hitbox):
            try:
                sounds.colisao.play()
            except Exception:
                pass

            # Perde uma vida
            game_manager.lose_life()

            # Se acabou as vidas
            if game_manager.game_over:
                try:
                    sounds.game_over.play()
                except Exception:
                    pass

            # Reposiciona carro após colisão
            enemy.actor.x = 900

# Função responsável por desenhar tudo na tela
def draw():
    screen.clear()

    # Desenha imagem de fundo
    screen.blit('background', (0, 0))

    # Desenha os objetos
    coin.draw()
    player.draw()
    traffic_light.draw()

    # Desenha todos os carros
    for enemy in enemies:
        enemy.draw()

    # Exibe informações do jogo
    screen.draw.text(
        f"Pontos: {game_manager.score}",
        (20, 20),
        fontsize=30,
        color="white",
        owidth=1,
        ocolor="black"
    )

    screen.draw.text(
        f"Vidas: {game_manager.lives}",
        (20, 55),
        fontsize=30,
        color="white",
        owidth=1,
        ocolor="black"
    )

    screen.draw.text(
        f"Moedas: {game_manager.coins}",
        (20, 90),
        fontsize=30,
        color="yellow",
        owidth=1,
        ocolor="black"
    )

    screen.draw.text(
        f"Recordes: {game_manager.records}",
        (20, 125),
        fontsize=30,
        color="white",
        owidth=1,
        ocolor="black"
    )

    # Mostra estado do semáforo
    texto_sinal = "Sinal: VERDE" if traffic_light.state == "GREEN" else "Sinal: VERMELHO"
    cor_sinal = "lime" if traffic_light.state == "GREEN" else "red"

    screen.draw.text(
        texto_sinal,
        (20, 160),
        fontsize=30,
        color=cor_sinal,
        owidth=1,
        ocolor="black"
    )

    # Mostra velocidade atual dos carros
    screen.draw.text(
        f"Velocidade: {nova_velocidade}",
        (20, 195),
        fontsize=30,
        color="white",
        owidth=1,
        ocolor="black"
    )

    # Tela de Game Over
    if game_manager.game_over:
        screen.draw.text(
            "GAME OVER",
            center=(WIDTH / 2, HEIGHT / 2 - 30),
            fontsize=60,
            color="red",
            owidth=1,
            ocolor="black"
        )

        screen.draw.text(
            "Pressione ESPAÇO para reiniciar",
            center=(WIDTH / 2, HEIGHT / 2 + 30),
            fontsize=30,
            color="white",
            owidth=1,
            ocolor="black"
        )

# Detecta quando uma tecla é pressionada
def on_key_down(key):

    # Se o jogo acabou e o jogador apertar espaço
    if game_manager.game_over and key == keys.SPACE:

        # Reinicia o jogo
        game_manager.reset()

        # Reposiciona os carros
        enemies[0].actor.x = 850
        enemies[0].actor.y = 295

        enemies[1].actor.x = 1100
        enemies[1].actor.y = 335

        enemies[2].actor.x = 1350
        enemies[2].actor.y = 375

        # Reposiciona o jogador
        player.actor.pos = (400, 390)

        # Gera nova moeda
        coin.collect()

# Inicia o jogo
pgzrun.go()


from pgzero.builtins import Actor

class Player:
    def __init__(self):
        # ComeÃ§a com a imagem do jogador parado no meio/baixo da tela
        self.actor = Actor('player_idle_1_small', (400, 390))
        self.speed = 5

    def update(self, keyboard):
        # Controles de movimento
        if keyboard.left and self.actor.x > 20:
            self.actor.x -= self.speed
        if keyboard.right and self.actor.x < 780:
            self.actor.x += self.speed
        if keyboard.up and self.actor.y > 20:
            self.actor.y -= self.speed
        if keyboard.down and self.actor.y < 420:
            self.actor.y += self.speed

    def draw(self):
        self.actor.draw()



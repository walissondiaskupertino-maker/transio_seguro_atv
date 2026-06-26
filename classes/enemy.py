from pgzero.builtins import Actor
import random

class Enemy:
    def __init__(self, x, y):
        # Sorteia visualmente entre o carro 1 e o carro 2
        self.actor = Actor('car_enemy_red_small_left', (x, y))
        self.speed = 4

    def update(self):
        self.actor.x -= self.speed  # Move para a esquerda
        
        # Se sumir da tela, reaparece lÃ¡ na direita em uma faixa surpresa
        if self.actor.x < -50:
            self.actor.x = 850
            self.actor.y = random.choice([295, 335, 375])  # Novas faixas para os inimigos

    def draw(self):
        self.actor.draw()







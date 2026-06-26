from pgzero.builtins import Actor
import random

class Enemy:
    def __init__(self, x, y):
        self.actor = Actor('car_enemy_red_small_left', (x, y))
        self.speed = 4

    def update(self):
        self.actor.x -= self.speed

        if self.actor.x < -50:
            self.actor.x = 850
            self.actor.y = random.choice([295, 335, 375])

    def draw(self):
        self.actor.draw()



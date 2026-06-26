from pgzero.builtins import Actor
import random

class Coin:
    def __init__(self):
        self.actor = Actor('coin', self.random_position())

    def random_position(self):
        return (random.randint(80, 720), random.choice([295, 335, 375]))

    def collect(self):
        self.actor.pos = self.random_position()

    def draw(self):
        self.actor.draw()

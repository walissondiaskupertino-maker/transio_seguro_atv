from pgzero.builtins import Actor
import time

class TrafficLight:
    def __init__(self, x, y):
        self.actor = Actor('traffic_light_green', (x, y))
        self.state = "GREEN"
        self.timer = time.time()

    def update(self):
        # Muda de cor a cada 5 segundos
        if time.time() - self.timer > 5:
            if self.state == "GREEN":
                self.actor.image = 'traffic_light_red'
                self.state = "RED"
            else:
                self.actor.image = 'traffic_light_green'
                self.state = "GREEN"
            self.timer = time.time()

    def draw(self):
        self.actor.draw()

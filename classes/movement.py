class Movement:
    def __init__(self, speed=5):
        self.speed = speed

    def move_left(self, actor):
        actor.x -= self.speed

    def move_right(self, actor):
        actor.x += self.speed

    def move_up(self, actor):
        actor.y -= self.speed

    def move_down(self, actor):
        actor.y += self.speed
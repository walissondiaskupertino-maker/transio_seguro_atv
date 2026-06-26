class Animation:
    def __init__(self, frames, speed=10):
        self.frames = frames
        self.speed = speed
        self.index = 0
        self.counter = 0

    def update(self):
        self.counter += 1

        if self.counter >= self.speed:
            self.counter = 0
            self.index = (self.index + 1) % len(self.frames)

    def current_frame(self):
        return self.frames[self.index]
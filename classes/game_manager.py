class GameManager:
    def __init__(self):
        self.score = 0
        self.lives = 3
        self.max_lives = 5
        self.game_over = False
        self.next_extra_life_score = 10
        self.coins = 0
        self.records = 0

    def add_score(self):
        if not self.game_over:
            self.score += 1
            self.check_extra_life()

    def add_coin(self):
        if not self.game_over:
            self.coins += 1
            self.records = self.coins // 30

    def check_extra_life(self):
        if self.score >= self.next_extra_life_score:
            if self.lives < self.max_lives:
                self.lives += 1
            self.next_extra_life_score += 10

    def reset(self):
        self.score = 0
        self.lives = 3
        self.game_over = False
        self.next_extra_life_score = 10
        self.coins = 0
        self.records = 0

    def lose_life(self):
        if not self.game_over:
            self.lives -= 1
            if self.lives <= 0:
                self.game_over = True

import random

class Enemy:
    def __init__(self: Enemy, health: int, boss: bool):
        self.health = health
        self.boss = boss

    def take_damage(self: Enemy):
        if not self.boss:
            self.health -= 10
        else:
            self.health -= 5

    def heal(self: Enemy):
        if not self.boss:
            self.health += 10

    def death(self):
        death_monologue = [
            "AAGGHH",
            "UGGHHH",
            "NOOOOO",
            "YOU WILL NEVER KILL ME",
            "I CANNOT DIE",
            "MAN WILL NEVER KILL ME"
        ]

        if self.health == 0:
            print(random.choices(death_monologue))
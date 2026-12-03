class Player:
    def __init__(self: Player, health: int, name: str):
        self.health: int = health
        self.name: str = name

    def take_damage(self: Player):
        self.health -= 10
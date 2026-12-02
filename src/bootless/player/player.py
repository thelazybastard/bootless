class Player:
    def __init__(self: Player, health: int, name: str):
        self.health: int = health
        self.name: str = name
        self.choices: list[str] = []


    # TODO: ADD ENEMY TYPE 
    def take_damage(self: Player, enemy_type):
        # TODO: PLAYER TAKES DAMAGE BASED ON ENEMY TYPE
        self.health -= 10

    # TODO: ADD MEDICINE TYPE
    def heal(self: Player, medicine_type: str):
        # TODO: PLAYER HEALS BASED ON MEDICINE TYPE
        self.health += 10

    def make_choices(self: Player, choice: str):
        # TODO: APPEND PLAYER CHOICES WHEN THEY MAKE ONE
        pass
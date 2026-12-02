class Player:
    def __init__(self: Player, health: int, name: str):
        self._health: int = health
        self._name: str = name
        self._choices: list[str] = []

    # TODO: ADD ENEMY TYPE 
    def take_damage(self: Player, enemy_type):
        # TODO: PLAYER TAKES DAMAGE BASED ON ENEMY TYPE
        pass

    # TODO: ADD MEDICINE TYPE
    def heal(self: Player, medicine_type):
        # TODO: PLAYER HEALS BASED ON MEDICINE TYPE
        pass

    def make_choices(self: Player, choice: str):
        # TODO: APPEND PLAYER CHOICES WHEN THEY MAKE ONE
        pass
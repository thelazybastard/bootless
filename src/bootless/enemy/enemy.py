class Enemy:
    def __init__(self: Enemy, health: int, boss: bool):
        self._health = health
        self._boss = boss

    # TODO: add weapon type
    def take_damage(self: Enemy, weapon_type):
        pass

    # enemies heal based on who is in their party
    def heal(self: Enemy, enemy_type: Enemy):
        pass

    def death(self):
        pass
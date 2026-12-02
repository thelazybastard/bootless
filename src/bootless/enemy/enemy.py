class Enemy:
    def __init__(self: Enemy, health: int, boss: bool):
        self.health = health
        self.boss = boss

    # TODO: add weapon type
    def take_damage(self: Enemy, weapon_type):
        pass

    # enemies heal based on who is in their party
    def heal(self: Enemy, enemy_type: Enemy):
        pass

    def death(self):
        pass
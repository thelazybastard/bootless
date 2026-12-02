class Enemy:
    def __init__(self: Enemy, health: int, boss: bool):
        self._health = health
        self._boss = boss

    @property
    def health(self: Enemy):
        return self._health

    @health.setter
    def health(self: Enemy, health: int):
        if not self._health < health:
            self._health = health

    @property
    def boss(self: Enemy):
        return self._boss

    @boss.setter
    def boss(self, Enemy, boss: bool):
        if not self._boss:
            self._boss = boss

    # TODO: add weapon type
    def take_damage(self: Enemy, weapon_type):
        pass

    # enemies heal based on who is in their party
    def heal(self: Enemy, enemy_type: Enemy):
        pass

    def death(self):
        pass
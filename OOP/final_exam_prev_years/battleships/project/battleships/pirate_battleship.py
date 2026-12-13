from project.battleships.base_battleship import BaseBattleship


class PirateBattleship(BaseBattleship):
    AMMUNITIONS = 80

    def __init__(self, name: str, health: int, hit_strength: int):
        self.ship_type = 'PirateBattleship'
        super().__init__(name, health, hit_strength, self.AMMUNITIONS)

    def attack(self):
        if (self.ammunition - 10) < 0:
            self.ammunition = 0
        else:
            self.ammunition -= 10




from project.battleships.base_battleship import BaseBattleship


class RoyalBattleship(BaseBattleship):
    AMMUNITIONS = 100

    def __init__(self, name: str, health: int, hit_strength: int):
        self.ship_type = 'RoyalBattleship'
        super().__init__(name, health, hit_strength, self.AMMUNITIONS)

    def attack(self):
        if (self.ammunition - 25) < 0:
            self.ammunition = 0
        else:
            self.ammunition -= 25

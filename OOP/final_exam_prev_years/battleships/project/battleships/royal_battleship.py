from project.battleships.base_battleship import BaseBattleship


class RoyalBattleship(BaseBattleship):
    AMMUNITIONS = 100

    def __init__(self, name: str, health: int, hit_strength: int):
        super().__init__(name, health, hit_strength, self.AMMUNATIONS)

    def attack(self):
        if (self.AMMUNITIONS - 25) < 0:
            self.AMMUNITIONS = 0
        else:
            self.AMMUNITIONS -= 25

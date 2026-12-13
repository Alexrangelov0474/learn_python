from project.battleships.base_battleship import BaseBattleship


class PirateBattleship(BaseBattleship):
    AMMUNITIONS = 80

    def __init__(self, name: str, health: int, hit_strength: int):
        super().__init__(name, health, hit_strength, self.AMMUNITIONS)

    def attack(self):
        if (self.AMMUNITIONS - 10) < 0:
            self.AMMUNITIONS = 0
        else:
            self.AMMUNITIONS -= 25




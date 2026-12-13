
from project.battleships.pirate_battleship import PirateBattleship
from project.zones.base_zone import BaseZone


class RoyalZone(BaseZone):
    VOLUME = 10
    def __init__(self, code: str):
        self.zone_type = 'RoyalZone'
        super().__init__(code, self.VOLUME)

    def zone_info(self):
        current_ships = self.get_ships()
        battleships_total_count = len(current_ships)
        pirateships_count = sum(1 for ship in current_ships if ship.ship_type == 'PirateBattleship')

        ship_names = ', '.join(ship.name for ship in current_ships)

        info = (f'"@Royal Zone Statistics@\n'
                f'Code: {self.code}; Volume: {self.volume}\n'
                f'Battleships currently in the Royal Zone: {battleships_total_count}, {pirateships_count} out of them are Pirate Battleships.')

        return f'{info}\n#{ship_names}#' if ship_names else info
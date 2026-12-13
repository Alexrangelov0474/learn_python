from project.battleships.royal_battleship import RoyalBattleship
from project.zones.base_zone import BaseZone


class PirateZone(BaseZone):
    VOLUME = 8
    def __init__(self, code: str):
        self.zone_type = 'PirateZone'
        super().__init__(code, self.VOLUME)

    def zone_info(self):
        current_ships = self.get_ships()
        battleships_total_count = len(current_ships)
        royalbattleships_count = sum(1 for ship in current_ships if ship.ship_type == 'RoyalBattleship')

        ship_names = ', '.join(ship.name for ship in current_ships)

        info = (f'"@Pirate Zone Statistics@\n'
                f'Code: {self.code}; Volume: {self.volume}\n'
                f'Battleships currently in the Pirate Zone: {battleships_total_count}, {royalbattleships_count} out of them are Royal Battleships.')

        return f'{info}\n#{ship_names}#' if ship_names else info
from project.battleships.base_battleship import BaseBattleship
from project.battleships.pirate_battleship import PirateBattleship
from project.battleships.royal_battleship import RoyalBattleship
from project.zones.base_zone import BaseZone
from project.zones.royal_zone import RoyalZone
from project.zones.pirate_zone import PirateZone


class BattleManager:
    ZONE_TYPES = {
        'RoyalZone': RoyalZone,
        'PirateZone': PirateZone
    }

    SHIP_TYPES = {
        'RoyalBattleship': RoyalBattleship,
        'PirateBattleship': PirateBattleship
    }

    def __init__(self):
        self.zones: list[BaseZone] = []
        self.ships: list[BaseBattleship] = []

    def add_zone(self, zone_type: str, zone_code: str):
        if zone_type not in self.ZONE_TYPES:
            raise Exception('Invalid zone type!')

        code = next((c for c in self.zones if c.code == zone_code), None)
        if code is not None:
            raise Exception('Zone already exists!')

        zone_class = self.ZONE_TYPES[zone_type]
        zone = zone_class(zone_code)
        self.zones.append(zone)
        return f'A zone of type {zone_type} was successfully added.'

    def add_battleship(self, ship_type: str, name: str, health: int, hit_strength: int):
        if ship_type not in self.SHIP_TYPES:
            raise Exception(f'{ship_type} is an invalid type of ship!')

        ship_class = self.SHIP_TYPES[ship_type]
        ship = ship_class(name, health, hit_strength)
        self.ships.append(ship)
        return f'A new {ship_type} was successfully added.'

    def add_ship_to_zone(self, zone: BaseZone, ship: BaseBattleship):
        if zone.volume <= 0:
            return f'Zone {zone.code} does not allow more participants!'

        if ship.health <= 0:
            return f'Ship {ship.name} is considered sunk! Participation not allowed!'

        if not ship.is_available:
            return f'Ship {ship.name} is not available and could not participate!'

        if (ship.ship_type.startswith('Royal') and zone.zone_type.startswith('Royal')) \
                or (ship.ship_type.startswith('Pirate') and zone.zone_type.startswith('Pirate')):
            ship.is_attacking = True
        else:
            ship.is_attacking = False

        zone.ships.append(ship)
        ship.is_available = False
        zone.volume -= 1
        return f'Ship {ship.name} successfully participated in zone {zone.code}.'

    def remove_battleship(self, ship_name: str):
        ship = next((ship for ship in self.ships if ship.name == ship_name), None)
        if ship is  None:
            return 'No ship with this name!'

        if not ship.is_available:
            return 'The ship participates in zone battles! Removal is impossible!'

        self.ships.remove(ship)
        return f'Successfully removed ship {ship_name}.'

    def start_battle(self, zone: BaseZone):

        strongest_attacker = max((ship for ship in zone.ships if ship.is_attacking), key=lambda s: s.hit_strength, default=None)
        healthiest_enemy = max((ship for ship in zone.ships if not ship.is_attacking), key=lambda s: s.health, default=None)



        if strongest_attacker is None or healthiest_enemy is None:
            return 'Not enough participants. The battle is canceled.'

        strongest_attacker.attack()
        healthiest_enemy.take_damage(strongest_attacker)

        if healthiest_enemy.health <= 0:
            zone.ships.remove(healthiest_enemy)
            self.ships.remove(healthiest_enemy)
            return f'{healthiest_enemy.name} lost the battle and was sunk.'

        elif strongest_attacker.ammunition <= 0:
            zone.ships.remove(strongest_attacker)
            self.ships.remove(strongest_attacker)
            return f'{strongest_attacker.name} ran out of ammunition and leaves.'

        return 'Both ships survived the battle.'

    def get_statistics(self):
        available_ships = [ship for ship in self.ships if ship.is_available]
        available_ships_count = len(available_ships)
        ships_names = ', '.join(ship.name for ship in available_ships)
        zones = sorted(self.zones, key=lambda z: z.code)
        zones_info = '\n'.join(zone.zone_info() for zone in zones)
        ships_info = f'#{ships_names}#' if ships_names else ""
        zones_count = len(zones)

        result = [f'Available Battleships: {available_ships_count}']
        if ships_info:
            result.append(ships_info)

        result.append('***Zones Statistics:***')
        result.append(f'Total Zones: {zones_count}')

        if zones_info:
            result.append(zones_info)

        return '\n'.join(result)


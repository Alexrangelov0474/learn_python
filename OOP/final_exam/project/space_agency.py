from project.astronauts.base_astronaut import BaseAstronaut
from project.astronauts.engineer_astronaut import EngineerAstronaut
from project.astronauts.scientist_astronaut import ScientistAstronaut
from project.stations.base_station import BaseStation
from project.stations.maintenance_station import MaintenanceStation
from project.stations.research_station import ResearchStation


class SpaceAgency:
    def __init__(self):
        self.astronauts: list[BaseAstronaut] = []
        self.stations: list[BaseStation] = []

    def add_astronaut(self, astronaut_type: str, astronaut_id_number: str, astronaut_salary: float):
        if  astronaut_type != EngineerAstronaut.SPECIALIZATION and astronaut_type != ScientistAstronaut.SPECIALIZATION:
            raise ValueError('Invalid astronaut type!')

        for astronaut in self.astronauts:
            if astronaut.id_number == astronaut_id_number:
                raise ValueError(f'"{astronaut_id_number} has been already added!')

        if astronaut_type == EngineerAstronaut.SPECIALIZATION:
            astronaut = EngineerAstronaut(astronaut_id_number, astronaut_salary)
        else:
            astronaut = ScientistAstronaut(astronaut_id_number, astronaut_salary)

        self.astronauts.append(astronaut)
        return f'{astronaut_id_number} is successfully hired as {astronaut_type}.'

    def add_station(self, station_type: str, station_name: str):
        if station_type not in ('ResearchStation', 'MaintenanceStation') :
            raise ValueError('Invalid station type!')

        for station in self.stations:
            if station.name == station_name:
                raise ValueError(f'"{station_name} has been already added!')

        if station_type == 'ResearchStation':
            station = ResearchStation(station_name)
        else:
            station = MaintenanceStation(station_name)

        self.stations.append(station)
        return f'{station_name} is successfully added as a {station_type}.'


    def assign_astronaut(self, station_name: str, astronaut_type: str):
        station = next((s for s in self.stations if s.name == station_name), None)
        if station is None:
            raise ValueError(f'Station {station_name} does not exist!')

        astronaut = next((a for a in self.astronauts if a.specialization == astronaut_type), None)
        if astronaut is None:
            raise ValueError("No available astronauts of the type!")

        if isinstance(station, ResearchStation):
            if astronaut_type != ScientistAstronaut.SPECIALIZATION:
                raise ValueError('Invalid astronaut specialization for this station!')
        elif isinstance(station, MaintenanceStation):
            if astronaut_type != EngineerAstronaut.SPECIALIZATION:
                raise ValueError('Invalid astronaut specialization for this station!')

        station.astronauts.append(astronaut)
        self.astronauts.remove(astronaut)
        station.capacity -= 1

        return f'{astronaut.id_number} is successfully assigned to {station_name}.'

    def train_astronauts(self, station: BaseStation, sessions_number: int):
        for _ in range(sessions_number):
            for astronaut in station.astronauts:
                astronaut.train()

        total_stamina = sum(astronaut.stamina for astronaut in station.astronauts)

        return f'{station.name} astronauts have {total_stamina} total stamina after {sessions_number} training session/s.'


    def retire_astronaut(self, station: BaseStation, astronaut_id_number: str):
        astronaut = next((a for a in self.astronauts if a.id_number == astronaut_id_number), None)
        if astronaut is None or astronaut.stamina == BaseAstronaut.MAX_STAMINA:
            return 'The retirement process was canceled.'

        station.astronauts.remove(astronaut)
        station.capacity += 1
        return f'Retired astronaut {astronaut_id_number}.'

    def agency_update(self, min_value: float):
        for station in self.stations:
            station.update_salaries(min_value)

        sorted_stations = sorted(
            self.stations,
            key=lambda s: (-len(s.astronauts), s.name)
        )

        available_astronauts_count = len(self.astronauts)
        stations_total_count = len(self.stations)

        total_available_capacity = sum(
            station.capacity for station in self.stations
        )

        result = [
            '*Space Agency Up-to-Date Report*',
            f'Total number of available astronauts: {available_astronauts_count}',
            f'**Stations count: {stations_total_count}; Total available capacity: {total_available_capacity}**'
        ]

        for station in sorted_stations:
            result.append(station.status())

        return '\n'.join(result)
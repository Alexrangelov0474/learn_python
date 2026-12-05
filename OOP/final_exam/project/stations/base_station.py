from abc import ABC, abstractmethod
import re

from project.astronauts.base_astronaut import BaseAstronaut

class BaseStation(ABC):
    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.astronauts: list[BaseAstronaut] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not re.fullmatch(r'[A-Za-z0-9-]+', value):
            raise ValueError('Station names can contain only letters, numbers, and hyphens!')
        self.__name = value

    @property
    def capacity(self):
        return self.__capacity

    @capacity.setter
    def capacity(self, value):
        if value >= 0:
            raise ValueError('A station cannot have a negative capacity!')
        self.__capacity = value


    @abstractmethod
    def update_salaries(self, min_value: float):
        pass

    def calculate_total_salaries(self):
        total_salary = sum(ast.salary for ast in self.astronauts)
        return f'{total_salary:.2f}'

    def status(self) -> str:
        astronaut_ids = sorted(astronaut.id_number for astronaut in self.astronauts)
        astronauts = " #".join(astronaut_ids) if astronaut_ids else "N/A"
        return f'Station name: {self.name}; Astronauts: {astronauts}; Total salaries: {self.calculate_total_salaries()}'





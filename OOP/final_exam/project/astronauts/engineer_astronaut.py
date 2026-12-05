from project.astronauts.base_astronaut import BaseAstronaut


class EngineerAstronaut(BaseAstronaut):
    SPECIALIZATION = 'EngineerAstronaut'
    STAMINA = 80
    def __init__(self, id_number: str, salary: float):
        super().__init__(id_number, salary, self.SPECIALIZATION, self.stamina)

    def train(self) -> None:
        if self.stamina + 5 <= BaseAstronaut.MAX_STAMINA:
            self.stamina += 5
        else:
            self.stamina = 100


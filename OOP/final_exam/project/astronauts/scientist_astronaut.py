from project.astronauts.base_astronaut import BaseAstronaut


class ScientistAstronaut(BaseAstronaut):
    SPECIALIZATION = 'ScientistAstronaut'
    STAMINA = 70
    def __init__(self, id_number: str, salary: float):
        super().__init__(id_number, salary, self.SPECIALIZATION, self.STAMINA)

    def train(self) -> None:
        if self.stamina + 3 <= BaseAstronaut.MAX_STAMINA:
            self.stamina += 3
        else:
            self.stamina = 100
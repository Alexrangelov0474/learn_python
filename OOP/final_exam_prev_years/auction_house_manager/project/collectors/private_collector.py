from project.collectors.base_collector import BaseCollector


class PrivateCollector(BaseCollector):
    START_MONEY = 25000.0
    START_SPACE = 3000

    def __init__(self, name:str):
        super().__init__(name, self.START_MONEY, self.START_SPACE)

    def increase_money(self) -> None:
        self.available_money += 5000.0

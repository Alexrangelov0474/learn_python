
from project.divers.base_diver import BaseDiver
from project.divers.free_diver import FreeDiver
from project.divers.scuba_diver import ScubaDiver
from project.fish.base_fish import BaseFish
from project.fish.deep_sea_fish import DeepSeaFish
from project.fish.predatory_fish import PredatoryFish

class NauticalCatchChallengeApp:
    DIVER_TYPES = {
        'FreeDiver': FreeDiver,
        'ScubaDiver': ScubaDiver
    }
    FISH_TYPES = {
        'PredatoryFish': PredatoryFish,
        'DeepSeaFish': DeepSeaFish
    }

    def __init__(self):
        self.divers: list[BaseDiver] = []
        self.fish_list: list[BaseFish] = []

    def dive_into_competition(self, diver_type: str, diver_name: str) -> str:
        if diver_type not in self.DIVER_TYPES:
            return f'{diver_type} is not allowed in our competition.'

        if any(d.name == diver_name for d in self.divers):
            return f'{diver_name} is already a participant.'

        class_type = self.DIVER_TYPES[diver_type]
        diver = class_type(diver_name)
        self.divers.append(diver)

        return f'{diver_name} is successfully registered for the competition as a {diver_type}.'

    def swim_into_competition(self, fish_type: str, fish_name: str, points: float) -> str:
        if fish_type not in self.FISH_TYPES:
            return f'{fish_type} is forbidden for chasing in our competition.'

        if any(f.name == fish_name for f in self.fish_list):
            return f'{fish_name} is already permitted.'

        class_type = self.FISH_TYPES[fish_type]
        fish = class_type(fish_name, points)
        self.fish_list.append(fish)

        return f'{fish_name} is allowed for chasing as a {fish_type}.'

    def chase_fish(self, diver_name: str, fish_name: str, is_lucky: bool) -> str:
        diver = next((d for d in self.divers if d.name == diver_name), None)
        fish = next((f for f in self.fish_list if f.name == fish_name), None)

        if diver is None:
            return f'{diver_name} is not registered for the competition.'

        if fish is None:
            return f'The {fish_name} is not allowed to be caught in this competition.'

        if diver.has_health_issue:
            return f'{diver_name} will not be allowed to dive, due to health issues.'

        if diver.oxygen_level < fish.time_to_catch:
            diver.miss(fish.time_to_catch)
            result = f'{diver_name} missed a good {fish_name}.'

        elif diver.oxygen_level == fish.time_to_catch:
            if is_lucky:
                diver.hit(fish)
                result = f'{diver_name} hits a {fish.points:.1f}pt. {fish_name}.'
            else:
                diver.miss(fish.time_to_catch)
                result = f'{diver_name} missed a good {fish_name}.'
        else:
            diver.hit(fish)
            result = f'{diver_name} hits a {fish.points:.1f}pt. {fish_name}.'

        if diver.oxygen_level == 0:
            diver.update_health_status()

        return result

    def health_recovery(self) -> str:
        heal_counter = 0
        unhealthy_divers = [d for d in self.divers if d.has_health_issue == True]

        for diver in unhealthy_divers:
            diver.update_health_status()
            diver.renew_oxy()
            heal_counter += 1
        return f'Divers recovered: {heal_counter}'

    def diver_catch_report(self, diver_name: str) -> str:
        diver = next((d for d in self.divers if d.name == diver_name), None)

        data = f'**{diver_name} Catch Report**\n'

        for fish in diver.catch:
            data += f'{fish.fish_details()}\n'

        return data.rstrip()

    def competition_statistics(self) -> str:
        sorted_divers = sorted(self.divers, key=lambda d: (-d.competition_points, -len(d.catch), d.name))
        filtered_divers = filter(lambda d: not d.has_health_issue, sorted_divers)

        data = '**Nautical Catch Challenge Statistics**\n'
        for diver in filtered_divers:
            data += f'{str(diver)}\n'

        return data.rstrip()



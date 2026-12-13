from project.artifacts.base_artifact import BaseArtifact
from project.collectors.base_collector import BaseCollector
from project.artifacts.renaissance_artifact import RenaissanceArtifact
from project.artifacts.contemporary_artifact import ContemporaryArtifact
from project.collectors.museum import Museum
from project.collectors.private_collector import PrivateCollector


class AuctionHouseManagerApp:
    COLLECTOR_TYPES = {
        'Museum': Museum,
        'PrivateCollector': PrivateCollector
    }
    ARTIFACT_TYPES = {
        'RenaissanceArtifact': RenaissanceArtifact,
        'ContemporaryArtifact': ContemporaryArtifact
    }

    def __init__(self):
        self.artifacts: list[BaseArtifact] = []
        self.collectors: list[BaseCollector] =[]

    def register_artifact(self, artifact_type: str, artifact_name: str, artifact_price: float, artifact_space: int) -> str:

        if artifact_type not in self.ARTIFACT_TYPES:
            raise ValueError('Unknown artifact type!')

        artifact = next((a for a in self.artifacts if a.name == artifact_name), None)
        if artifact is not None:
            raise ValueError(f'{artifact_name} has been already registered!')


        artifact_class = self.ARTIFACT_TYPES[artifact_type]
        artifact = artifact_class(artifact_name, artifact_price, artifact_space)
        self.artifacts.append(artifact)
        return f'{artifact_name} is successfully added to the auction as {artifact_type}.'

    def register_collector(self, collector_type: str, collector_name: str) -> str:

        if collector_type not in self.COLLECTOR_TYPES:
            raise ValueError('Unknown collector type!')

        collector = next((c for c in self.collectors if c.name == collector_name), None)
        if collector is not None:
            raise ValueError(f'{collector_name} has been already registered!')

        collector_class = self.COLLECTOR_TYPES[collector_type]
        collector = collector_class(collector_name)
        self.collectors.append(collector)

        return f'{collector_name} is successfully registered as a {collector_type}.'

    def perform_purchase(self, collector_name: str, artifact_name: str) -> str:
        collector = next((c for c in self.collectors if c.name == collector_name), None)
        if collector is None:
            raise ValueError(f'Collector {collector_name} is not registered to the auction!')

        artifact = next((a for a in self.artifacts if a.name == artifact_name), None)
        if artifact is None:
            raise ValueError(f'Artifact {artifact_name} is not registered to the auction!')

        if not collector.can_purchase(artifact.price, artifact.space_required):
            return 'Purchase is impossible.'

        self.artifacts.remove(artifact)
        collector.purchased_artifacts.append(artifact)
        collector.available_money -= artifact.price
        collector.available_space -= artifact.space_required
        return f'{collector_name} purchased {artifact_name} for a price of {artifact.price:.2f}.'

    def remove_artifact(self, artifact_name: str) -> str:
        artifact = next((a for a in self.artifacts if a.name == artifact_name), None)
        if artifact is None:
            return 'No such artifact.'
        self.artifacts.remove(artifact)
        return f'Removed {artifact.artifact_information()}'

    def fundraising_campaigns(self, max_money: float) -> str:
        collectors_receive_fund_counter = 0
        for collector in self.collectors:
            if collector.available_money <= max_money:
                collector.increase_money()
                collectors_receive_fund_counter += 1
        return f'{collectors_receive_fund_counter} collector/s increased their available money.'

    def get_auction_report(self) -> str:
        sorted_collectors = sorted(self.collectors, key=lambda c: (-len(c.purchased_artifacts), c.name))
        purchased_artifacts_sum = sum(len(c.purchased_artifacts) for c in self.collectors)
        available_artifacts_count = len(self.artifacts)
        collector_info = '\n'.join(str(c) for c in sorted_collectors)
        return (f'**Auction statistics**\n'
                f'Total number of sold artifacts: {purchased_artifacts_sum}\n'
                f'Available artifacts for sale: {available_artifacts_count}\n'
                f'***\n'
                f'{collector_info}')

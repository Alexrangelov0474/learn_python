from project.artifacts.base_artifact import BaseArtifact
from project.collectors.base_collector import BaseCollector
from project.artifacts.renaissance_artifact import RenaissanceArtifact
from project.artifacts.contemporary_artifact import ContemporaryArtifact
from project.collectors.museum import Museum
from project.collectors.private_collector import PrivateCollector


class AuctionHouseManagerApp:
    def __init__(self):
        self.artifacts: list[BaseArtifact] = []
        self.collectors: list[BaseCollector] =[]

    def register_artifact(self, artifact_type: str, artifact_name: str, artifact_price: float, artifact_space: int):
        ARTIFACT_TYPES = {
            'RenaissanceArtifact': RenaissanceArtifact,
            'ContemporaryArtifact': ContemporaryArtifact
        }
        if artifact_type not in ARTIFACT_TYPES:
            raise ValueError('Unknown artifact type!')

        artifact = next((a for a in self.artifacts if a.name == artifact_name), None)
        if artifact is not None:
            raise ValueError(f'{artifact_name} has been already registered!')


        artifact_class = ARTIFACT_TYPES[artifact_type]
        artifact = artifact_class(artifact_name, artifact_price, artifact_space)
        self.artifacts.append(artifact)
        return f'{artifact_name} is successfully added to the auction as {artifact_type}.'

    def register_collector(self, collector_type: str, collector_name: str):
        COLLECTOR_TYPES = {
            'Museum': Museum,
            'PrivateCollector': PrivateCollector
        }
        if collector_type not in COLLECTOR_TYPES:
            raise ValueError('Unknown collector type!')

        collector = next((c for c in self.collectors if c.name == collector_name), None)
        if collector is not None:
            raise ValueError(f'{collector_name} has been already registered!')

        collector_class = COLLECTOR_TYPES[collector_type]
        collector = collector_class(collector_name)
        self.collectors.append(collector)

        return f'{collector_name} is successfully registered as a {collector_type}.'

    def perform_purchase(self, collector_name: str, artifact_name: str):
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
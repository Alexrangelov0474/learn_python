from project.artifacts.base_artifact import BaseArtifact


class RenaissanceArtifact(BaseArtifact):
    def __init__(self, name: str, price: float, space_required: int):
        super().__init__(name, price, space_required)

    def artifact_information(self) -> str:
        return f'Renaissance Artifact: {self.name}; Price: {self.price}; Required space: {self.space_required}'

    
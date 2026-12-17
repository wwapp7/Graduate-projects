from abc import ABC, abstractmethod
from core.dataset import MatchDataset

class AnalysisBase(ABC):
    def __init__(self, dataset: MatchDataset):
        self.dataset = dataset

    @abstractmethod
    def run(self):
        pass

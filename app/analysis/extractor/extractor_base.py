from abc import ABC, abstractmethod


class ExtractorBase(ABC):
    # Defines the common interface for all extractors

    @abstractmethod
    def extract(self, source):
        # Extracts information from the provided source
        raise NotImplementedError("Must be implemented")

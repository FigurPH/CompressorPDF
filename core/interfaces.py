from abc import ABC, abstractmethod

class ICompressor(ABC):
    @abstractmethod
    def compress(self, input_path:str, output_path:str, intensity:int) -> int:
        pass

    @abstractmethod
    def merge(self, input_paths, output_path) -> int:
        pass

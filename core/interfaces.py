from abc import ABC, abstractmethod

class ICompressor(ABC):
    @abstractmethod
    def compress(self, input_path:str, output_path:str, intensity:int) -> int:
        pass

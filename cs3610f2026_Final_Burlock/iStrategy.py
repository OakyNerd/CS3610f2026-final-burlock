from abc import ABC, abstractmethod

class iStrategy(ABC):
    @abstractmethod
    def execute_strategy(self):
        pass




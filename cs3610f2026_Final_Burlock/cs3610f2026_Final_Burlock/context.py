from concreteStrategy import *

class Context:
    def __init__(self, strategy=None):
        # Context maintains a reference to one of the concrete strategies
        self.__strategy = strategy

    def set_strategy(self, strategy):
        # Exposes a setter to replace the strategy
        # associated with the context at runtime
        self.__strategy = strategy

    def execute_strategy(self):
        # Context calls the execution method on the linked strategy object
        return self.__strategy.execute_strategy()

from concreteStrategy import *
from concreteHandlers import *

class leaveSystem:

    current_strategy: iStrategy = None

    def setStrategy(self, strat: Strategy):
        self.current_strategy = strat

    def do_something(self):
        return self.current_strategy.execute_strategy()

from iStrategy import iStrategy

class regularStrategy(iStrategy):
    #For handling regular leave requests
    def execute_strategy(self):
        return "Executing Regular Strategy"

class criticalStrategy(iStrategy):
    #For handling critical leave requests
    def execute_strategy(self):
        return "Executing Critical Strategy"

class specialStrategy(iStrategy):
    #For handling special leave requests
    def execute_strategy(self):
        return "Executing Special Strategy"

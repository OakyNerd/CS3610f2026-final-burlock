
class Request:

    employeeType = ""
    leaveType = ""
    leaveLength = 0

    def __init__(self, et, lt, ll):
        self.employeeType = et
        self.leaveType = lt
        self.leaveLength = ll

    def get_length(self):
        return self.leaveLength

    def get_type(self):
        return self.leaveType

    def get_tier(self):
        return self.employeeType

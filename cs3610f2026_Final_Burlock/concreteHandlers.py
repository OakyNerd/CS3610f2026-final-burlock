from iHandler import AbstractHandler
from request import Request


class managerHandler(AbstractHandler):
    def handle_request(self, request: Request)-> str:
        #All requests can be approved or denied here. Nowhere to pass.

class hrHandler(AbstractHandler):
    def handle_request(self, request: Request)-> str:
        if request.get_length() > 21:
            print(f"Request passed up")
            return super().handle_request(request)
        else:
            #Based on the reason for leave and employee tier we deploy a different strategy HERE

class projectLeaderHandler(AbstractHandler):
    def handle_request(self, request: Request)-> str:
        if request.get_length() > 14:
            print(f"Request passed up")
            return super().handle_request(request)
        else:
            #Based on the reason for leave and employee tier we deploy a different strategy HERE

class teamLeaderHandler(AbstractHandler):
    def handle_request(self, request: Request)-> str:
        if request.get_length() > 7:
            print(f"Request passed up")
            return super().handle_request(request)
        else:
            #Based on the reason for leave and employee tier we deploy a different strategy HERE


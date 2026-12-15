from abc import ABC, abstractmethod
from request import Request
from concreteStrategy import *

class iHandler(ABC):
    @abstractmethod
    def handle_request(self, request: Request):
        pass

class abstractHandler(iHandler):

    _next_handler: iHandler = None

    def set_next(self, handler: iHandler) -> iHandler:
        self._next_handler = handler
        return handler

    @abstractmethod
    def handle_request(self, request) -> str:
        if self._next_handler:
            return self._next_handler.handle_request(request)

        return None





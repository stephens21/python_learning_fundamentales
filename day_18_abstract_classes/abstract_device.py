from abc import ABC, abstractmethod

class AbstractDevice(ABC):
    def __init__(self, name, ip_address):
        self.name = name
        self.ip_address = ip_address

    @abstractmethod
    def diagnostic(self):
        pass


class Router(AbstractDevice):
    def __init__(self, name, ip_address):
        super().__init__(name, ip_address)
        

    def diagnostic(self):
        general_result = f"General diagnostic: {self.name} - {self.ip_address}"
        return general_result

router = Router("Router1", "192.168.1.1")
print(router.diagnostic())
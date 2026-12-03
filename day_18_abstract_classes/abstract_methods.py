from abc import ABC, abstractmethod

class AbstractDevice(ABC):
    def __init__(self, name, ip_address):
        self.name = name
        self.ip_address = ip_address

    @abstractmethod
    def connect(self):
        pass
    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def diagnostic(self):
        pass


class Router(AbstractDevice):
    def __init__(self, name, ip_address, is_online):
        super().__init__(name, ip_address)
        self.is_online = is_online

    def connect(self):
        if self.is_online:
            return f"{self.name} ({self.ip_address}) is online."
        else:
            return f"{self.name} ({self.ip_address}) is offline."

    def disconnect(self):
        return f"{self.name} ({self.ip_address}) has been disconnected."

    def diagnostic(self):
        return f"{self.name} ({self.ip_address}) diagnostic information."



class Server(AbstractDevice):
    def __init__(self, name, ip_address, is_online):
        super().__init__(name, ip_address)
        self.is_online = is_online

    def connect(self):
        if self.is_online:
            return f"{self.name} ({self.ip_address}) is online."
        else:
            return f"{self.name} ({self.ip_address}) is offline."

    def disconnect(self):
        return f"{self.name} ({self.ip_address}) has been disconnected."

    def diagnostic(self):
        return f"{self.name} ({self.ip_address}) diagnostic information."


class Printer(AbstractDevice):
    def __init__(self, name, ip_address, is_online):
        super().__init__(name, ip_address)
        self.is_online = is_online

    def connect(self):
        if self.is_online:
            return f"{self.name} ({self.ip_address}) is online."
        else:
            return f"{self.name} ({self.ip_address}) is offline."

    def disconnect(self):
        return f"{self.name} ({self.ip_address}) has been disconnected."

    def diagnostic(self):
        return f"{self.name} ({self.ip_address}) diagnostic information."


router = Router("Router1", "192.168.1.1", True)
server = Server("Server1", "192.168.1.2", True)
printer = Printer("Printer1", "192.168.1.3", False)

devices = [router, server, printer]

for device in devices:
    print("===============================")
    print(device.connect())
    print(device.disconnect())
    print(device.diagnostic())
    print("===============================\n")

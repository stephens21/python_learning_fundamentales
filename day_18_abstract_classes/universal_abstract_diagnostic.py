from abc import ABC, abstractmethod

class Device(ABC):
    def __init__(self, name, ip_address, brand):
        self.name = name
        self.ip_address = ip_address
        self.brand = brand

    def display_information(self):
        return f"General diagnostic: {self.name} {self.ip_address} - Brand: {self.brand}"

    @abstractmethod
    def diagnostic(self):
        pass

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

class Router(Device):
    def __init__(self, name, ip_address, brand, is_online):
        super().__init__(name, ip_address, brand)
        self.is_online = is_online

    def diagnostic(self):
        general_result = super().display_information()
        if self.is_online:
            return f"{general_result}\nNetwork connection OK"
        else:
            return f"{general_result}\nNetwork connection FAILED"

    def connect(self):
        if self.is_online:
            return f"{self.name} ({self.ip_address}) is online."
        else:
            return f"{self.name} ({self.ip_address}) is offline."

    def disconnect(self):
        return f"{self.name} ({self.ip_address}) has been disconnected."

class Server(Device):
    def __init__(self, name, ip_address, brand, cpu_usage, memory_usage, is_online):
        super().__init__(name, ip_address, brand)
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage
        self.is_online = is_online

    def diagnostic(self):
        general_result = super().display_information()
        cpu_status = self.diagnostic_cpu()
        memory_status = self.diagnostic_memory()
        return f"{general_result}\nCPU {cpu_status} - RAM {memory_status}"

    def diagnostic_cpu(self):
        if self.cpu_usage >= 90:
            return "CRITICAL"
        elif self.cpu_usage >= 70:
            return "WARNING"
        else:
            return "NORMAL"

    def diagnostic_memory(self):
        if self.memory_usage >= 90:
            return "CRITICAL"
        elif self.memory_usage >= 70:
            return "WARNING"
        else:
            return "NORMAL"

    def connect(self):
        if self.is_online:
            return f"{self.name} ({self.ip_address}) is online."
        else:
            return f"{self.name} ({self.ip_address}) is offline."

    def disconnect(self):
        return f"{self.name} ({self.ip_address}) has been disconnected."

class Printer(Device):
    def __init__(self, name, ip_address, brand, toner_level, is_online):
        super().__init__(name, ip_address, brand)
        self.toner_level = toner_level
        self.is_online = is_online

    def diagnostic(self):
        general_result = super().display_information()
        toner_status = self.diagnostic_toner()
        return f"{general_result}\nToner {toner_status}"

    def diagnostic_toner(self):
        if self.toner_level >= 90:
            return "CRITICAL"
        elif self.toner_level >= 70:
            return "WARNING"
        else:
            return "NORMAL"

    def connect(self):
        if self.is_online:
            return f"{self.name} ({self.ip_address}) is online."
        else:
            return f"{self.name} ({self.ip_address}) is offline."

    def disconnect(self):
        return f"{self.name} ({self.ip_address}) has been disconnected."

def run_diagnostics(devices):
    for device in devices:
        print("=====================================")
        print(device.connect())
        print(device.diagnostic())
        print(device.disconnect())
        print("=====================================")  


devices = [
    Router(name="Router-01", ip_address="192.168.1.1", brand="Cisco", is_online=True),
    Router(name="Router-02", ip_address="192.168.1.2", brand="Cisco", is_online=False),
    Server(name="Server-01", ip_address="192.168.1.3", brand="Dell", cpu_usage=85, memory_usage=75, is_online=True),
    Server(name="Server-02", ip_address="192.168.1.4", brand="Dell", cpu_usage=90, memory_usage=80, is_online=False),
    Printer(name="Printer-01", ip_address="192.168.1.5", brand="HP", toner_level=80, is_online=True),
    Printer(name="Printer-02", ip_address="192.168.1.6", brand="HP", toner_level=70, is_online=False)
]

run_diagnostics(devices)
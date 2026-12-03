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
    def get_device_type(self):
        pass

class Router(Device):
    def __init__(self, name, ip_address, brand):
        super().__init__(name, ip_address, brand)

    def diagnostic(self):
        general_result = super().display_information()
        if self.is_online:
            return f"{general_result}\nNetwork connection OK"
        else:
            return f"{general_result}\nNetwork connection FAILED"

    def get_device_type(self):
        return f"{self.name} is a {self.brand} Router"

class Server(Device):
    def __init__(self, name, ip_address, brand, cpu_usage, memory_usage):
        super().__init__(name, ip_address, brand)
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage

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

    def get_device_type(self):
        return f"{self.name} is a {self.brand} Server"

class Printer(Device):
    def __init__(self, name, ip_address, brand, toner_level):
        super().__init__(name, ip_address, brand)
        self.toner_level = toner_level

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

    def get_device_type(self):
        return f"{self.name} is a {self.brand} Printer"


router = Router("Router1", "192.168.1.1", "Cisco", True)
server = Server("Server1", "192.168.1.2", "Dell", 85, 75)
printer = Printer("Printer1", "192.168.1.3", "HP", 80)

devices = [router, server, printer]

for device in devices:
    print("===============================")

    print(device.diagnostic())
    print(device.get_device_type())
    print("===============================\n")
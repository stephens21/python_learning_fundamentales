from abc import ABC, abstractmethod

class Device(ABC):
    def __init__(self, name, ip_address):
        self.name = name
        self.ip_address = ip_address

    @abstractmethod
    def diagnostic(self):
        return f"General diagnostic: {self.name} {self.ip_address}"

    
class Router(Device):
    def __init__(self, name, ip_address, is_online):
        super().__init__(name, ip_address)
        self.is_online = is_online

    def diagnostic(self):
        general_result = super().diagnostic()
        if self.is_online:
            return f"{general_result}\nNetwork connection OK"
        else:
            return f"{general_result}\nNetwork connection FAILED"

class Server(Device):
    def __init__(self, name, ip_address, cpu_usage, memory_usage):
        super().__init__(name, ip_address)
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage

    def diagnostic(self):
        general_result = super().diagnostic()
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


class Printer(Device):
    def __init__(self, name, ip_address, is_online):
        super().__init__(name, ip_address)
        self.is_online = is_online

    def diagnostic(self):
        general_result = super().diagnostic()
        if self.is_online:
            return f"{general_result}\nPrinter is online"
        else:
            return f"{general_result}\nPrinter is offline"  



class DiagnosticLogger:
    
    def log(self, message):
        print(f"[LOG] {message}")


class ConnectionManager:
    
    def connect(self, device):
        print(f"Connecting to {device.name}...")

    def disconnect(self, device):
        print(f"Disconnecting from {device.name}...")


class DiagnosticEngine:
    
    def __init__(self, logger, connection_manager, devices):
        self.logger = logger
        self.connection_manager = connection_manager
        self.devices = devices

    def run_diagnostics(self):
        for device in self.devices:
            self.logger.log(f"Running diagnostics on {device.name}...")
            self.connection_manager.connect(device)
            result = device.diagnostic()
            self.logger.log(result)
            self.connection_manager.disconnect(device)

router_1 = Router(name="Router", ip_address="192.168.1.1", is_online=True)
router_2 = Router(name="Router", ip_address="192.168.1.2", is_online=True)

server_1 = Server(name="Server", ip_address="192.168.1.3", cpu_usage=65, memory_usage=70)
server_2 = Server(name="Server", ip_address="192.168.1.4", cpu_usage=80, memory_usage=85)

printer_1 = Printer(name="Printer", ip_address="192.168.1.5", is_online=False)
printer_2 = Printer(name="Printer", ip_address="192.168.1.6", is_online=True)

devices = [router_1, router_2, server_1, server_2, printer_1, printer_2]

logger = DiagnosticLogger()
connection_manager = ConnectionManager()

diagnostic_engine = DiagnosticEngine(logger, connection_manager, devices)
diagnostic_engine.run_diagnostics()
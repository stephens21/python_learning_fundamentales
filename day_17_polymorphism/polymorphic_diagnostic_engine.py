class Device:
    def __init__(self, name, ip_address):
        self.name = name
        self.ip_address = ip_address

    def diagnostic(self):
        return f"General diagnostic: {self.name} ({self.ip_address})"

class Router(Device):
    def __init__(self, name, ip_address, isOnline):
        super().__init__(name, ip_address)
        self.isOnline = isOnline


    def diagnostic(self):
        general_result = super().diagnostic()
        if self.isOnline == True:
            return f'{general_result}\nNetwork connection OK'
        else:
            return f'{general_result}\nNetwork connection FAILED'
        

class Server(Device):
    def __init__(self, name, ip_address, cpu_usage, memory_usage):
        super().__init__(name, ip_address)
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage

    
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


    def diagnostic(self):
        general_result = super().diagnostic()
        cpu = self.diagnostic_cpu()
        ram = self.diagnostic_memory()
        return f'{general_result}\nCPU {cpu} - RAM {ram}'
        
        
class Printer(Device):
    def __init__(self, name, ip_address, toner_usage):
        super().__init__(name, ip_address)
        self.toner_usage = toner_usage

    def diagnostic_toner(self):
        if self.toner_usage >= 90:
            return "HIGH"
        elif self.toner_usage >= 70:
            return "NORMAL"
        else:
            return "LOW"

    def diagnostic(self):
        general_result = super().diagnostic()
        toner = self.diagnostic_toner()
        return f'{general_result}\nToner level {toner}'




devices = [
    Router(name="Router-01", ip_address="192.168.122.1", isOnline=True),
      Server(name="Server-01", ip_address="192.168.1.1", cpu_usage=34, memory_usage=55),
      Printer(name="Printer-01", ip_address="192.168.1.0", toner_usage=20)
      ]

def run_diagnostics(devices):
    print("================================")
    print("UNIVERSAL DIAGNOSTIC PLATFORM")
    print("================================")
    for device in devices:
        print(f"\nDevice: {device.name}")
        print(device.diagnostic())
        print("--------------------------------")

run_diagnostics(devices)
class Device:
    def __init__(self, name):
        self.name = name

    def diagnostic(self):
        return f"General device diagnostic : {self.name}"

class Router(Device):
    def diagnostic(self):
        return f"Router device diagnostic"

class Server(Device):
    def diagnostic(self):
        return f"Server device diagnostic"

class Printer(Device):
    def diagnostic(self):
        return f"Printer device diagnostic"


devices = [Router(name="Router-01"), Server(name="Server-01"), Printer(name="Printer-01"), Router(name="Router-01"), Printer(name="Printer-02")]

for device in devices:
    print(device.name)
    print(device.diagnostic())
    print("-------------------------\n")
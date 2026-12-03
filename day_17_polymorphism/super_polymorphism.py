class Device:
    def __init__(self, name, ip_address):
        self.name = name
        self.ip_address = ip_address

    def diagnostic(self):
        return f"General  diagnostic : {self.name}"

class Router(Device):
    def diagnostic(self):
        general_diagnostic = super().diagnostic()
        return (general_diagnostic + "\nRouter : connectivité réseau")

class Server(Device):
    def diagnostic(self):
        general_diagnostic = super().diagnostic()
        return (general_diagnostic + "\nServer : CPU et mémoire")




devices = [Router(name="Router-01", ip_address="192.168.1.1"),
    Server(name="Server-01", ip_address="192.168.1.10")]

for device in devices:
    print(device.name)
    print(device.diagnostic())
    print("-------------------------\n")
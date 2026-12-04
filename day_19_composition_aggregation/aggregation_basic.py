
class Device:
    def __init__(self, name):
        self.name = name


    def diagnostic(self):
        return f"{self.name} is running diagnostics."

class DiagnosticEngine:
    def __init__(self, devices):
        self.devices = devices

    def run(self):
        for device in self.devices:
            print(device.diagnostic())

router = Device("Router")
server = Device("Server")
printer = Device("Printer")

devices = [router, server, printer]

diagnostic_engine = DiagnosticEngine(devices)
diagnostic_engine.run()
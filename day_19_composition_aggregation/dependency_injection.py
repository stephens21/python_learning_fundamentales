
class DiagnosticLogger:
    
    def log(self, message):
        print(f"[LOG] {message}")


class ConnectionManager:
    
    def connect(self, device):
        print(f"Connecting to {device.name}...")

    def disconnect(self, device):
        print(f"Disconnecting from {device.name}...")

class DiagnosticEngine:
    
    def __init__(self, logger, connection_manager):
        self.logger = logger
        self.connection_manager = connection_manager

    def run_diagnostics(self, device):
        self.logger.log(f"Running diagnostics on {device.name}...")
        self.connection_manager.connect(device)
        print(device.diagnostic())
        self.connection_manager.disconnect(device)

class Device:
    
    def __init__(self, name):
        self.name = name

    def diagnostic(self):
        return f"{self.name} is running diagnostics."


device = Device("Router")
logger = DiagnosticLogger()
connection_manager = ConnectionManager()
engine = DiagnosticEngine(logger, connection_manager)
engine.run_diagnostics(device)
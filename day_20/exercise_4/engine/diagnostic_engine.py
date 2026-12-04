class DiagnosticEngine:
    def __init__(self,logger, devices):
        self.logger = logger
        self.devices = devices

    def run(self):
        for device in self.devices:
            self.logger.log(f"Running diagnostics on {device.name}...")
            print(device.diagnostic())
from devices import device
from services import diagnostic_logger

devices = [
    device.Device("Router-01", "192.168.1.1", 45, 50),
    device.Device("Server-01", "192.168.1.2", 95, 92),
    device.Device("PLC-01", "192.168.1.3", 75, 80)
]

logger = diagnostic_logger.DiagnosticLogger()

for item in devices:
    logger.log(message=f"Running diagnostic on {item.name}...")
    result = device.diagnostic(item)
    print(f"{result}")
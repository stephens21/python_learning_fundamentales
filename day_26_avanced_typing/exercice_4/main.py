from services import device_validator as validator
from models import device as d


devices = [
    
d.Device(name="Router-01", ip_address="192.168.1.1", cpu_usage=45, memory_usage=50, is_connected=True),
d.Device(name="Server-01", ip_address="192.168.1.2", cpu_usage=95, memory_usage=92, is_connected=True),
d.Device(name="PLC-01", ip_address=None, cpu_usage=75, memory_usage=80, is_connected=False)
]

for device in devices:
    try:
        print(f"============================================")
        print(f"Starting Validation for device : {device.name}")
        print(f"============================================\n")

        result = validator.validate_device(device=device)
        print(f"Device validator is {result}\n")

        ip_address = device.ip_address
        if ip_address is None:
            ip_address = "IP not available"

        print(f"Device : {device.name}")
        print(f"IP : {ip_address}")
        print(f"CPU: {device.cpu_usage}%")
        print(f"Memory : {device.memory_usage}%")
        print(f"Connected : {device.is_connected}\n")

        print(f"============================================")
        print(f"End Validation result for device : {device.name}")
        print(f"============================================\n")

        


    except (TypeError, ValueError) as error:
        print(f"Data error : {error}")

    

    

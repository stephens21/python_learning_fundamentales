from dataclasses import dataclass

@dataclass
class Device:
    name:str
    ip_address:str
    cpu_usage:float
    memory_usage:float
    is_connected:bool

devices = [
    
Device(name="Router-01", ip_address="192.168.1.1", cpu_usage=45, memory_usage=50, is_connected=True),
Device(name="Server-01", ip_address="192.168.1.2", cpu_usage=95, memory_usage=92, is_connected=True),
Device(name="PLC-01", ip_address="192.168.1.3", cpu_usage=75, memory_usage=80, is_connected=False)
]

for device in devices:
    print(f"{device}\n")
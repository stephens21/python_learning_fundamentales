from dataclasses import dataclass, field

@dataclass
class Device:
    name:str
    ip_address:str | None = None
    cpu_usage:float = 0.0
    memory_usage:float = 0.0
    is_connected:bool = False

    alerts:list[str]= field(default_factory=list)


router = Device(name="Router-01")
server = Device(name="Server-01", ip_address="192.168.1.2", cpu_usage=95, memory_usage=92, is_connected=False)



print("======================")
print(f"{router}\n")
print(f"{server}\n")

router.alerts.append("CPU usage is High")

print("======================")
print(f"{router.alerts}\n")
print(f"{server.alerts}\n")


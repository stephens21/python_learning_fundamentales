from dataclasses import dataclass, field

@dataclass
class DeviceMetrics:
    ip_address:str | None = None
    cpu_usage:float = 0.0
    memory_usage:float = 0.0
    is_connected:bool = False

    alerts:list[str]= field(default_factory=list)
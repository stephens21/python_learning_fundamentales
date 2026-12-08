from typing import Optional

class Device:
    def __init__(self, name:str, ip_address:Optional[str], cpu_usage:float, memory_usage:float, is_connected:bool):
        self.name = name
        self.ip_address = ip_address
        self.cpu_usage = cpu_usage
        self.memory_usage = memory_usage
        self.is_connected = is_connected